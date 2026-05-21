import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('healthcare_data.csv')
print(f"✅ Rows: {len(df):,} | Columns: {df.shape[1]}")
print(f"\n❓ Missing Values:\n{df.isnull().sum()}")

# ── Key Metrics ────────────────────────────────────
print(f"\n👥 Total Patients    : {len(df):,}")
print(f"💰 Avg Treatment Cost: ₹{df['Treatment_Cost'].mean():,.2f}")
print(f"📅 Avg Treatment Days: {df['Treatment_Days'].mean():.1f} days")
print(f"✅ Recovery Rate     : {(df['Outcome']=='Recovered').mean()*100:.1f}%")
print(f"⚠️  High Risk Patients: {(df['Risk_Score']=='High').sum():,}")

sns.set_theme(style="whitegrid")

# ── Plot 1: Disease Distribution ───────────────────
plt.figure(figsize=(10,5))
disease_counts = df['Disease'].value_counts()
sns.barplot(x=disease_counts.index, y=disease_counts.values,
            hue=disease_counts.index, palette='Set2', legend=False)
plt.title('Patient Count by Disease', fontsize=14)
plt.xlabel('Disease'); plt.ylabel('Number of Patients')
plt.xticks(rotation=30)
plt.tight_layout(); plt.savefig('plot1_disease.png'); plt.show()
print("✅ Plot 1 saved!")

# ── Plot 2: Age Distribution ───────────────────────
plt.figure(figsize=(10,5))
sns.histplot(df['Age'], bins=30, kde=True, color='steelblue')
plt.title('Age Distribution of Patients', fontsize=14)
plt.xlabel('Age'); plt.ylabel('Count')
plt.tight_layout(); plt.savefig('plot2_age.png'); plt.show()
print("✅ Plot 2 saved!")

# ── Plot 3: Outcome Distribution ──────────────────
plt.figure(figsize=(7,7))
outcome = df['Outcome'].value_counts()
plt.pie(outcome.values, labels=outcome.index, autopct='%1.1f%%',
        colors=sns.color_palette('pastel'), startangle=140)
plt.title('Patient Outcome Distribution', fontsize=14)
plt.tight_layout(); plt.savefig('plot3_outcome.png'); plt.show()
print("✅ Plot 3 saved!")

# ── Plot 4: Risk Score by Disease ─────────────────
plt.figure(figsize=(11,5))
risk_disease = df.groupby(['Disease','Risk_Score']).size().unstack()
risk_disease.plot(kind='bar', stacked=True,
                  colormap='RdYlGn', figsize=(11,5))
plt.title('Risk Score Distribution by Disease', fontsize=14)
plt.xlabel('Disease'); plt.ylabel('Patient Count')
plt.xticks(rotation=30); plt.legend(title='Risk Score')
plt.tight_layout(); plt.savefig('plot4_risk.png'); plt.show()
print("✅ Plot 4 saved!")

# ── Plot 5: Avg Treatment Cost by Disease ─────────
plt.figure(figsize=(10,5))
avg_cost = df.groupby('Disease')['Treatment_Cost'].mean().sort_values(ascending=False)
sns.barplot(x=avg_cost.index, y=avg_cost.values,
            hue=avg_cost.index, palette='magma', legend=False)
plt.title('Average Treatment Cost by Disease (₹)', fontsize=14)
plt.xlabel('Disease'); plt.ylabel('Avg Cost (₹)')
plt.xticks(rotation=30)
plt.tight_layout(); plt.savefig('plot5_cost.png'); plt.show()
print("✅ Plot 5 saved!")

print("\n🎉 Healthcare Analysis Complete!")