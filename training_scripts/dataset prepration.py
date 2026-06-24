import os
import pandas as pd
import tensorflow as tf

# --- Paths ---
base_folder = r"E:\data chest xray"
metadata_path = os.path.join(base_folder, "Data_Entry_2017.csv")
output_tfrecord_dir = r"B:\prepared_tf_records"
os.makedirs(output_tfrecord_dir, exist_ok=True)

# --- Unique Labels ---
unique_labels = ['No Finding', 'Atelectasis', 'Cardiomegaly', 'Effusion',
                 'Infiltration', 'Mass', 'Nodule', 'Pneumonia', 'Pneumothorax']

# --- Label Encoding ---
def encode_labels(label_string):
    """
    Encode label string into a multi-hot vector.
    """
    if pd.isna(label_string) or label_string.strip() == '':
        return [0] * len(unique_labels)  # Handle missing labels
    if label_string == 'No Finding':
        return [1] + [0] * (len(unique_labels) - 1)
    return [0] + [1 if label in label_string.split('|') else 0 for label in unique_labels[1:]]

# --- TFRecord Serialization ---
def serialize_example(image, label):
    """
    Create a TFRecord example from image and label tensors.
    """
    feature = {
        'image': tf.train.Feature(bytes_list=tf.train.BytesList(value=[image.numpy().tobytes()])),
        'label': tf.train.Feature(int64_list=tf.train.Int64List(value=label))
    }
    example = tf.train.Example(features=tf.train.Features(feature=feature))
    return example.SerializeToString()

# --- Preprocess Image ---
def preprocess_image(img_path):
    """
    Preprocess an image: decode, resize, normalize.
    """
    try:
        # Read and decode image
        img = tf.io.read_file(img_path)
        img = tf.image.decode_image(img, channels=3, expand_animations=False)

        # Resize and normalize pixel values
        img = tf.image.resize(img, [224, 224])
        img = tf.cast(img, tf.float32) / 255.0  # Normalize to [0, 1]

        return img
    except Exception as e:
        print(f"Error processing image {img_path}: {e}")
        return None

# --- Process and Save TFRecords ---
def process_individual_batches(batch_nums):
    """
    Process and save each batch as an individual TFRecord file.
    """
    for batch_num in batch_nums:
        output_tfrecord = os.path.join(output_tfrecord_dir, f"batch_{str(batch_num).zfill(3)}.tfrecord")

        print(f"--- Processing Batch {batch_num} ---")
        with tf.io.TFRecordWriter(output_tfrecord) as writer:
            # Construct folder path
            folder_name = f"images_{str(batch_num).zfill(3)}"
            folder_path = os.path.join(base_folder, folder_name, "images")
            if not os.path.exists(folder_path):
                print(f"ERROR: Folder does not exist: {folder_path}")
                continue

            # Load metadata
            metadata = pd.read_csv(metadata_path)
            metadata['Image Path'] = metadata['Image Index'].apply(lambda x: os.path.join(folder_path, x))
            metadata['Valid Path'] = metadata['Image Path'].apply(os.path.exists)

            # Filter valid paths
            valid_metadata = metadata[metadata['Valid Path']]
            invalid_metadata = metadata[~metadata['Valid Path']]
            print(f"Batch {batch_num}: Valid images: {len(valid_metadata)}, Invalid images: {len(invalid_metadata)}")

            # Preprocess images and write to TFRecord
            for idx, row in valid_metadata.iterrows():
                img = preprocess_image(row['Image Path'])
                if img is not None:
                    label = encode_labels(row['Finding Labels'])
                    example = serialize_example(img, label)
                    writer.write(example)
                else:
                    print(f"Skipping image: {row['Image Path']}")

        print(f"TFRecord saved: {output_tfrecord}")

# --- Main Execution ---
if __name__ == "__main__":
    batch_nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]  # Specify batch numbers
    process_individual_batches(batch_nums)
