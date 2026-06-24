import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from tensorflow.keras.mixed_precision import set_global_policy
from sklearn.utils.class_weight import compute_class_weight

# Enable mixed precision for memory optimization
set_global_policy('mixed_float16')

# --- Paths and Settings ---
base_tfrecord_dir = r"B:\prepared_tf_records"
batch_files = [os.path.join(base_tfrecord_dir, f"batch_{str(i).zfill(3)}.tfrecord") for i in range(1, 13)]  # 12 batches
unique_labels = ['No Finding', 'Atelectasis', 'Cardiomegaly', 'Effusion',
                 'Infiltration', 'Mass', 'Nodule', 'Pneumonia', 'Pneumothorax']
num_classes = len(unique_labels)
batch_size = 4  # Optimized for GPU memory constraints
max_epochs_per_batch = 10  # Number of epochs per batch
patience = 5
split_ratios = (0.7, 0.2, 0.1)  # Train/Validation/Test split ratios

# --- Focal Loss Implementation ---
def focal_loss(y_true, y_pred, gamma=2.0, alpha=0.25):
    """
    Compute the focal loss for multi-label classification.
    """
    epsilon = tf.keras.backend.epsilon()
    y_pred = tf.clip_by_value(y_pred, epsilon, 1.0 - epsilon)
    pt = tf.where(tf.equal(y_true, 1), y_pred, 1 - y_pred)
    loss = -alpha * tf.pow(1.0 - pt, gamma) * tf.math.log(pt)
    return tf.reduce_mean(loss, axis=-1)

# --- TFRecord Parsing ---
def _parse_tfrecord_function(proto):
    """
    Parse a single TFRecord example into image and label tensors.
    """
    feature_description = {
        'image': tf.io.FixedLenFeature([], tf.string),
        'label': tf.io.FixedLenFeature([num_classes], tf.int64)
    }
    example = tf.io.parse_single_example(proto, feature_description)

    # Deserialize and preprocess image
    image = tf.io.decode_raw(example['image'], tf.float32)
    image = tf.reshape(image, [224, 224, 3])
    label = example['label']

    return image, label

def load_tfrecord_dataset(tfrecord_path):
    """
    Load TFRecord dataset lazily.
    """
    dataset = tf.data.TFRecordDataset(tfrecord_path)
    dataset = dataset.map(_parse_tfrecord_function, num_parallel_calls=tf.data.AUTOTUNE)
    return dataset

# --- Split Dataset ---
def split_dataset(dataset, split_ratios):
    """
    Split dataset into train, validation, and test sets.
    """
    total_samples = sum(1 for _ in dataset)
    train_size = int(total_samples * split_ratios[0])
    val_size = int(total_samples * split_ratios[1])

    train_dataset = dataset.take(train_size).shuffle(1000).batch(batch_size).cache().prefetch(tf.data.AUTOTUNE)
    remaining = dataset.skip(train_size)
    val_dataset = remaining.take(val_size).batch(batch_size).cache().prefetch(tf.data.AUTOTUNE)
    test_dataset = remaining.skip(val_size).batch(batch_size).cache().prefetch(tf.data.AUTOTUNE)

    return train_dataset, val_dataset, test_dataset

# --- Build Model ---
def build_model(num_classes):
    """
    Build a ResNet50-based model with all layers unfrozen.
    """
    base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    base_model.trainable = True  # Unfreeze all layers for fine-tuning

    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.5),  # Dropout to prevent overfitting
        layers.Dense(128, activation='relu'),
        layers.Dense(num_classes, activation='sigmoid')  # Multi-label classification
    ])
    return model

# --- Train the Model ---
def train_model(model, train_ds, val_ds, max_epochs, patience, class_weights=None):
    """
    Train the model with early stopping and learning rate scheduling.
    """
    early_stopping = EarlyStopping(
        monitor='val_loss',  # Monitor validation loss
        patience=patience,   # Stop if no improvement for 'patience' epochs
        restore_best_weights=True  # Restore the best weights after stopping
    )

    reduce_lr = ReduceLROnPlateau(
        monitor='val_loss', factor=0.1, patience=3, min_lr=1e-6  # Reduce LR when validation loss plateaus
    )

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-4),  # Start with a low learning rate
        loss=focal_loss,  # Use focal loss for better handling of class imbalance
        metrics=['accuracy']
    )

    print("\nTraining begins...")
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=max_epochs,
        verbose=1,
        class_weight=class_weights,  # Apply class weights
        callbacks=[early_stopping, reduce_lr]
    )
    return history

# --- Main Execution ---
if __name__ == "__main__":
    model_save_path = "effi/model_final.h5"

    # Initialize or load the model
    if not os.path.exists(model_save_path):
        print("Initializing new model with all ResNet50 layers unfrozen...")
        model = build_model(num_classes)
    else:
        print(f"Loading model from {model_save_path}...")
        model = tf.keras.models.load_model(model_save_path, custom_objects={'focal_loss': focal_loss})

    for i, batch_file in enumerate(batch_files, start=1):
        print(f"\n--- Processing Batch {i} ---")
        dataset = load_tfrecord_dataset(batch_file)

        print("Splitting dataset into train, validation, and test sets...")
        train_ds, val_ds, test_ds = split_dataset(dataset, split_ratios)

        print("\nCalculating class weights...")
        labels = np.concatenate([y.numpy() for _, y in train_ds], axis=0)
        class_weights = compute_class_weight('balanced', classes=np.arange(num_classes), y=labels.argmax(axis=1))
        class_weights_dict = dict(enumerate(class_weights))

        print("\nTraining the model...")
        train_model(model, train_ds, val_ds, max_epochs_per_batch, patience, class_weights_dict)

        print(f"Saving model after training Batch {i}...")
        model.save(model_save_path)  # Save the model in .h5 format
        print(f"Model saved to {model_save_path}.")

        print("\n--- Final Evaluation ---")
        results = model.evaluate(test_ds, verbose=1)
        print(f"Test Loss: {results[0]}, Test Accuracy: {results[1]}")

    print("\nTraining completed successfully.")
