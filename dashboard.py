import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

df = pd.read_csv('healthcare_data.csv')
sns.set_theme(style="whitegrid")

fig = plt.figure(figsize=(18, 12))
fig.suptitle('Healthcare Data Analysis Dashboard — 500K Patient Records',
             fontsize=18, fontweight='bold', color='#1A5276', y=0.98)

gs = gridspec.GridSpec(3, 3, figure=fig, hspace=0.5, wspace=0.4)

# ── KPI Cards ──────────────────────────────────────
ax1 = fig.add_subplot(gs[0, 0])
ax1.text(0.5, 0.6, f"{len(df):,}", ha='center', va='center',
         fontsize=20, fontweight='bold', color='#1A5276')
ax1.text(0.5, 0.2, 'Total Patients', ha='center', fontsize=11, color='gray')
ax1.axis('off'); ax1.set_facecolor('#EBF5FB')

ax2 = fig.add_subplot(gs[0, 1])
ax2.text(0.5, 0.6, f"₹{df['Treatment_Cost'].mean():,.0f}",
         ha='center', va='center', fontsize=20, fontweight='bold', color='#1E8449')
ax2.text(0.5, 0.2, 'Avg Treatment Cost', ha='center', fontsize=11, color='gray')
ax2.axis('off'); ax2.set_facecolor('#EAFAF1')

ax3 = fig.add_subplot(gs[0, 2])
recovery = (df['Outcome']=='Recovered').mean()*100
ax3.text(0.5, 0.6, f"{recovery:.1f}%", ha='center', va='center',
         fontsize=20, fontweight='bold', color='#7D3C98')
ax3.text(0.5, 0.2, 'Recovery Rate', ha='center', fontsize=11, color='gray')
ax3.axis('off'); ax3.set_facecolor('#F5EEF8')

# ── Disease Count ──────────────────────────────────
ax4 = fig.add_subplot(gs[1, 0:2])
disease = df['Disease'].value_counts()
sns.barplot(x=disease.index, y=disease.values, hue=disease.index,
            palette='Set2', legend=False, ax=ax4)
ax4.set_title('Patient Count by Disease', fontweight='bold')
ax4.set_xlabel(''); ax4.set_ylabel('Patients')
plt.setp(ax4.xaxis.get_majorticklabels(), rotation=30)

# ── Outcome Pie ────────────────────────────────────
ax5 = fig.add_subplot(gs[1, 2])
outcome = df['Outcome'].value_counts()
ax5.pie(outcome.values, labels=outcome.index, autopct='%1.1f%%',
        colors=sns.color_palette('pastel'), startangle=140)
ax5.set_title('Patient Outcomes', fontweight='bold')

# ── Avg Cost by Disease ────────────────────────────
ax6 = fig.add_subplot(gs[2, 0:2])
avg_cost = df.groupby('Disease')['Treatment_Cost'].mean().sort_values(ascending=False)
sns.barplot(x=avg_cost.index, y=avg_cost.values, hue=avg_cost.index,
            palette='magma', legend=False, ax=ax6)
ax6.set_title('Avg Treatment Cost by Disease (₹)', fontweight='bold')
ax6.set_xlabel(''); ax6.set_ylabel('Cost (₹)')
plt.setp(ax6.xaxis.get_majorticklabels(), rotation=30)

# ── Risk Score Pie ─────────────────────────────────
ax7 = fig.add_subplot(gs[2, 2])
risk = df['Risk_Score'].value_counts()
ax7.pie(risk.values, labels=risk.index, autopct='%1.1f%%',
        colors=['#E74C3C','#F39C12','#2ECC71'], startangle=140)
ax7.set_title('Risk Score Distribution', fontweight='bold')

plt.savefig('Healthcare_Dashboard.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Healthcare Dashboard saved!")