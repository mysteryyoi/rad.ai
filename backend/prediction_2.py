import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
import cv2

# --- Load Trained Model ---
model_path = r"chest_xray_model.h5"  # Update with your model path
model = load_model(model_path, custom_objects={'focal_loss': None})  # Add custom_objects if needed
print("Model loaded successfully.")

# --- Unique Labels ---
unique_labels = [
    'Cardiomegaly', 'Emphysema', 'Effusion', 'Hernia', 'Infiltration',
    'Mass', 'Nodule', 'Atelectasis', 'Pneumothorax', 'Pleural_Thickening',
    'Pneumonia', 'Fibrosis', 'Edema', 'Consolidation'
]


# --- Preprocessing Function ---
def preprocess_image(img_path):
    """
    Preprocess image for prediction.
    - Resize to 224x224
    - Normalize pixel values to [0, 1]
    """
    image = cv2.imread(img_path)  # Read the image
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)  # Convert BGR to RGB
    image = cv2.resize(image, (224, 224))  # Resize to 224x224
    image = image / 255.0  # Normalize to [0, 1]
    image = np.expand_dims(image, axis=0)  # Add batch dimension
    return image


# --- Grad-CAM Heatmap Generation ---
def make_gradcam_heatmap(img_array, model, last_conv_layer_name, pred_index=None):
    """
    Generate Grad-CAM heatmap for visualization
    """
    # Create model that maps input image to last conv layer output + predictions
    grad_model = tf.keras.models.Model(
        [model.inputs],
        [model.get_layer(last_conv_layer_name).output, model.output]
    )

    # Compute gradient of top predicted class
    with tf.GradientTape() as tape:
        last_conv_layer_output, preds = grad_model(img_array)
        if pred_index is None:
            pred_index = tf.argmax(preds[0])
        class_channel = preds[:, pred_index]

    # Gradient of output neuron with respect to output feature map
    grads = tape.gradient(class_channel, last_conv_layer_output)

    # Pool gradients and generate heatmap
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    last_conv_layer_output = last_conv_layer_output[0]
    heatmap = last_conv_layer_output @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    # Normalize heatmap between 0-1
    heatmap = tf.maximum(heatmap, 0) / tf.math.reduce_max(heatmap)
    return heatmap.numpy()


def save_heatmap(img_array, heatmap, heatmap_path, alpha=0.5):
    """
    Save the heatmap visualization
    """
    # Rescale heatmap to 0-255
    heatmap = np.uint8(255 * heatmap)

    # Use jet colormap
    jet = cv2.COLORMAP_JET
    heatmap_colored = cv2.applyColorMap(heatmap, jet)

    # Resize heatmap to original image size
    heatmap_colored = cv2.resize(heatmap_colored, (img_array.shape[1], img_array.shape[0]))

    # Convert original image to RGB
    img = cv2.cvtColor(np.uint8(img_array * 255), cv2.COLOR_RGB2BGR)

    # Superimpose heatmap on original image
    superimposed_img = heatmap_colored * alpha + img * (1 - alpha)
    superimposed_img = np.clip(superimposed_img, 0, 255).astype(np.uint8)

    # Save the result
    cv2.imwrite(heatmap_path, superimposed_img)


# --- Prediction Function with Heatmap ---
def predict_chest_xray(img_path):
    """
    Predict the labels for a given chest X-ray image with heatmap generation
    """
    # Preprocess the image
    img_array = preprocess_image(img_path)
    original_img = img_array[0]  # Remove batch dimension

    # Get predictions
    probabilities = model.predict(img_array)[0]

    # Identify top predictions (multi-label case)
    threshold = 0.5  # Adjust as needed
    predictions = [{"label": unique_labels[i], "confidence": float(prob)}
                  for i, prob in enumerate(probabilities) if prob > threshold]

    # If no predictions exceed threshold
    if not predictions:
        predictions = [{"label": "No significant finding", "confidence": 0.0}]

    # Generate heatmap for top prediction
    heatmap_path = os.path.join(os.path.dirname(img_path), "heatmap.png")

    try:
        # Find last convolutional layer (adjust for your DenseNet version)
        last_conv_layer_name = None
        for layer in model.layers[::-1]:
            if 'conv' in layer.name:
                last_conv_layer_name = layer.name
                break

        if last_conv_layer_name:
            # Get the index of the top predicted class
            top_pred_index = np.argmax(probabilities)

            # Generate heatmap
            heatmap = make_gradcam_heatmap(
                img_array, model, last_conv_layer_name, top_pred_index)

            # Save heatmap visualization
            save_heatmap(original_img, heatmap, heatmap_path)
        else:
            heatmap_path = None
    except Exception as e:
        print(f"Heatmap generation failed: {str(e)}")
        heatmap_path = None

    # Format the output to match Dash callback expectations
    return {
        "heatmap_path": heatmap_path,
        "predictions": predictions
    }


# --- Test the Prediction Function ---
# --- Test the Prediction Function ---
if __name__ == "__main__":
    # Test with an example image
    test_image_path = r"E:\data chest xray\test_image.png"  # Replace with your test image path
    if os.path.exists(test_image_path):
        prediction = predict_chest_xray(test_image_path)
        print("Prediction Results:")

        # Ensure we're working with the correct dictionary structure
        if "predictions" in prediction:
            for pred in prediction["predictions"]:
                # Safely format the output
                try:
                    confidence = float(pred["confidence"]) * 100
                    print(f"{pred['label']}: {confidence:.2f}%")
                except (KeyError, ValueError) as e:
                    print(f"Error formatting prediction: {e}")
        else:
            print("No predictions found in results")

        if prediction.get("heatmap_path"):
            print(f"Heatmap saved to: {prediction['heatmap_path']}")
            # Display the heatmap
            img = cv2.imread(prediction["heatmap_path"])
            cv2.imshow("Heatmap", img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    else:
        print(f"Test image not found: {test_image_path}")