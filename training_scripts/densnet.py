import numpy as np
import pandas as pd
import os
from glob import glob
import matplotlib.pyplot as plt
from itertools import chain
from sklearn.model_selection import train_test_split
from keras.preprocessing.image import ImageDataGenerator
from keras.applications.mobilenet import MobileNet
from keras.layers import GlobalAveragePooling2D, Dense, Dropout
from keras.models import Sequential

# Load data
all_xray_df = pd.read_csv('../input/Data_Entry_2017.csv')
all_image_paths = {os.path.basename(x): x for x in glob(os.path.join('..', 'input', 'images*', '*', '*.png'))}
print('Scans found:', len(all_image_paths), ', Total Headers:', all_xray_df.shape[0])

# Map image paths and convert patient age
all_xray_df['path'] = all_xray_df['Image Index'].map(all_image_paths.get)
all_xray_df['Patient Age'] = all_xray_df['Patient Age'].str[:-1].astype(int)

# Count and plot label occurrences
label_counts = all_xray_df['Finding Labels'].value_counts()[:15]
fig, ax1 = plt.subplots(figsize=(12, 8))
ax1.bar(np.arange(len(label_counts)) + 0.5, label_counts)
ax1.set_xticks(np.arange(len(label_counts)) + 0.5)
ax1.set_xticklabels(label_counts.index, rotation=90)

# Clean and split labels
all_xray_df['Finding Labels'] = all_xray_df['Finding Labels'].str.replace('No Finding', '')
all_labels = np.unique(list(chain(*all_xray_df['Finding Labels'].str.split('|'))))
all_labels = [label for label in all_labels if label]

# Create binary columns for each label
for c_label in all_labels:
    if c_label:  # Skip empty labels
        all_xray_df[c_label] = all_xray_df['Finding Labels'].apply(lambda finding: 1.0 if c_label in finding else 0)

# Filter labels based on minimum cases
MIN_CASES = 1000
filtered_labels = [c_label for c_label in all_labels if all_xray_df[c_label].sum() > MIN_CASES]
print('Clean Labels ({}): {}'.format(len(filtered_labels), [(c_label, int(all_xray_df[c_label].sum())) for c_label in filtered_labels]))

# Sample weights for balancing
sample_weights = all_xray_df['Finding Labels'].str.split('|').apply(len).values + 4e-2
sample_weights /= sample_weights.sum()
all_xray_df = all_xray_df.sample(40000, weights=sample_weights)

# Prepare for training
all_xray_df['disease_vec'] = all_xray_df[filtered_labels].values.tolist()
train_df, valid_df = train_test_split(all_xray_df, test_size=0.25, random_state=2018, stratify=all_xray_df['Finding Labels'].str[:4])
print('Train:', train_df.shape[0], 'Validation:', valid_df.shape[0])

# Image data generator
IMG_SIZE = (128, 128)
core_idg = ImageDataGenerator(samplewise_center=True,
                              samplewise_std_normalization=True,
                              horizontal_flip=True,
                              height_shift_range=0.05,
                              width_shift_range=0.1,
                              rotation_range=5,
                              shear_range=0.1,
                              fill_mode='reflect',
                              zoom_range=0.15)

def flow_from_dataframe(img_data_gen, in_df, path_col, y_col, **dflow_args):
    base_dir = os.path.dirname(in_df[path_col].values[0])
    print('## Ignore next message from keras, values are replaced anyways')
    df_gen = img_data_gen.flow_from_directory(base_dir, class_mode='sparse', **dflow_args)
    df_gen.filenames = in_df[path_col].values
    df_gen.classes = np.stack(in_df[y_col].values)
    df_gen.samples = in_df.shape[0]
    df_gen.n = in_df.shape[0]
    df_gen._set_index_array()
    df_gen.directory = ''  # since we have the full path
    print('Reinserting dataframe: {} images'.format(in_df.shape[0]))
    return df_gen

train_gen = flow_from_dataframe(core_idg, train_df, path_col='path', y_col='disease_vec', target_size=IMG_SIZE, color_mode='grayscale', batch_size=32)
valid_gen = flow_from_dataframe(core_idg, valid_df, path_col='path', y_col='disease_vec', target_size=IMG_SIZE, color_mode='grayscale', batch_size=256)

# Generate a fixed dataset for evaluation
test_X, test_Y = next(flow_from_dataframe(core_idg, valid_df, path_col='path', y_col='disease_vec', target_size=IMG_SIZE, color_mode='grayscale', batch_size=1024))

# Visualize training samples
t_x, t_y = next(train_gen)
fig, m_axs = plt.subplots(4, 4, figsize=(16, 16))
for (c_x, c_y, c_ax) in zip(t_x, t_y, m_axs.flatten()):
    c_ax.imshow(c_x[:, :, 0], cmap='bone', vmin=-1.5, vmax=1.5)
    c_ax.set_title(', '.join([n_class for n_class, n_score in zip(filtered_labels, c_y) if n_score > 0.5]))
    c_ax.axis('off')

# Build the model
base_mobilenet_model = MobileNet(input_shape=t_x.shape[1:], include_top=False, weights=None)
multi_disease_model = Sequential([
    base_mobilenet_model,
    GlobalAveragePooling2D(),
    Dropout(0.5),
    Dense(512),
    Dropout(0.5),
    Dense(len(filtered_labels), activation='sigmoid')
])
multi_disease_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['binary_accuracy', 'mae'])
multi_disease_model.summary()
