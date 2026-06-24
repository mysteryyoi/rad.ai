import pandas as pd


data = pd.read_csv('E:\data chest xray\Data_Entry_2017.csv')
print(data.info())

print(data.isnull().sum())

print(data.describe)

import seaborn as sns
import matplotlib.pyplot as plt
sns.histplot(data['Patient Age'], bins=30, kde=True, color='blue')
plt.title('Distribution of Patient Age')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

gender_counts = data['Patient Gender'].value_counts()
gender_counts.plot(kind='bar', color=['pink', 'lightblue'])
plt.title('Patient Gender Distribution')
plt.xlabel('Gender')
plt.ylabel('Frequency')
plt.show()


# Co-occurrence analysis
finding_counts = data['Finding Labels'].value_counts()
print(finding_counts.head(10))

# Cross-tab analysis: Findings vs. Patient Age Groups
data['Age Group'] = pd.cut(data['Patient Age'], bins=[0, 18, 40, 60, 80, 120],
                               labels=['Child', 'Young Adult', 'Middle-Aged', 'Senior', 'Elderly'])
cross_tab = pd.crosstab(data['Age Group'], data['Finding Labels'])
print(cross_tab)
# Co-occurrence analysis
finding_counts =data['Finding Labels'].value_counts()
print(finding_counts.head(10))

# Cross-tab analysis: Findings vs. Patient Age Groups
data['Age Group'] = pd.cut(data['Patient Age'], bins=[0, 18, 40, 60, 80, 120],
                               labels=['Child', 'Young Adult', 'Middle-Aged', 'Senior', 'Elderly'])
cross_tab = pd.crosstab(data['Age Group'], data['Finding Labels'])
print(cross_tab)


bbox_data = pd.read_csv(r"E:\data chest xray\BBox_List_2017.csv")
print(bbox_data.columns)

