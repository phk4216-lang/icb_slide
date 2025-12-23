
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import koreanize_matplotlib
import matplotlib as mpl
from matplotlib import font_manager
font_path = '/usr/share/fonts/truetype/nanum/NanumGothic.ttf'
fontprop = font_manager.FontProperties(fname=font_path)
mpl.rc('font', family='NanumGothic')
mpl.rc('axes', unicode_minus=False)
plt.rcParams['font.family'] = fontprop.get_name()
import os

# 한글 폰트 설정 및 스타일 초기화
plt.style.use('default')

# 데이터셋 로드
df = sns.load_dataset('penguins')

# 데이터 기본 정보
basic_info = []
basic_info.append('## 데이터셋 기본 정보\n')
basic_info.append(str(df.info()))
basic_info.append('\n')
basic_info.append('### 결측치 개수\n')
basic_info.append(str(df.isnull().sum()))
basic_info.append('\n')
basic_info.append('### 기초 통계\n')
basic_info.append(str(df.describe(include='all')))

# 결과 저장 폴더 생성
os.makedirs('figures', exist_ok=True)

with open('penguins_analysis.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(basic_info))

# 10개 이상의 그래프 시각화 및 저장
plot_info = []
plot_info.append('\n## 시각화 결과\n')



# 1. 종별 개수 막대그래프
plt.figure(figsize=(6,4))
ax = sns.countplot(x='species', data=df)
plt.title('펭귄 종별 개수', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/species_count.png')
plt.close()
plot_info.append('### 펭귄 종별 개수\n![](figures/species_count.png)\n')


# 2. 성별 개수 막대그래프
plt.figure(figsize=(6,4))
ax = sns.countplot(x='sex', data=df)
plt.title('펭귄 성별 개수', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/sex_count.png')
plt.close()
plot_info.append('### 펭귄 성별 개수\n![](figures/sex_count.png)\n')


# 3. 섬별 개수 막대그래프
plt.figure(figsize=(6,4))
ax = sns.countplot(x='island', data=df)
plt.title('펭귄 서식 섬별 개수', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/island_count.png')
plt.close()
plot_info.append('### 펭귄 서식 섬별 개수\n![](figures/island_count.png)\n')


# 4. 종별 부리 길이(boxplot)
plt.figure(figsize=(6,4))
ax = sns.boxplot(x='species', y='bill_length_mm', data=df)
plt.title('종별 부리 길이(mm) 분포', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/bill_length_by_species.png')
plt.close()
plot_info.append('### 종별 부리 길이(mm) 분포\n![](figures/bill_length_by_species.png)\n')


# 5. 종별 부리 깊이(boxplot)
plt.figure(figsize=(6,4))
ax = sns.boxplot(x='species', y='bill_depth_mm', data=df)
plt.title('종별 부리 깊이(mm) 분포', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/bill_depth_by_species.png')
plt.close()
plot_info.append('### 종별 부리 깊이(mm) 분포\n![](figures/bill_depth_by_species.png)\n')


# 6. 종별 체중(boxplot)
plt.figure(figsize=(6,4))
ax = sns.boxplot(x='species', y='body_mass_g', data=df)
plt.title('종별 체중(g) 분포', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/body_mass_by_species.png')
plt.close()
plot_info.append('### 종별 체중(g) 분포\n![](figures/body_mass_by_species.png)\n')


# 7. 부리 길이 히스토그램
plt.figure(figsize=(6,4))
ax = sns.histplot(df['bill_length_mm'].dropna(), kde=True)
plt.title('부리 길이(mm) 히스토그램', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/bill_length_hist.png')
plt.close()
plot_info.append('### 부리 길이(mm) 히스토그램\n![](figures/bill_length_hist.png)\n')


# 8. 부리 깊이 히스토그램
plt.figure(figsize=(6,4))
ax = sns.histplot(df['bill_depth_mm'].dropna(), kde=True)
plt.title('부리 깊이(mm) 히스토그램', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/bill_depth_hist.png')
plt.close()
plot_info.append('### 부리 깊이(mm) 히스토그램\n![](figures/bill_depth_hist.png)\n')


# 9. 체중 히스토그램
plt.figure(figsize=(6,4))
ax = sns.histplot(df['body_mass_g'].dropna(), kde=True)
plt.title('체중(g) 히스토그램', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/body_mass_hist.png')
plt.close()
plot_info.append('### 체중(g) 히스토그램\n![](figures/body_mass_hist.png)\n')


# 10. 부리 길이 vs 부리 깊이 산점도
plt.figure(figsize=(6,4))
ax = sns.scatterplot(x='bill_length_mm', y='bill_depth_mm', hue='species', data=df)
plt.title('부리 길이(mm)와 부리 깊이(mm) 산점도', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/bill_length_vs_depth.png')
plt.close()
plot_info.append('### 부리 길이(mm)와 부리 깊이(mm) 산점도\n![](figures/bill_length_vs_depth.png)\n')


# 11. 체중 vs 부리 길이 산점도
plt.figure(figsize=(6,4))
ax = sns.scatterplot(x='bill_length_mm', y='body_mass_g', hue='species', data=df)
plt.title('체중(g)과 부리 길이(mm) 산점도', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/body_mass_vs_bill_length.png')
plt.close()
plot_info.append('### 체중(g)과 부리 길이(mm) 산점도\n![](figures/body_mass_vs_bill_length.png)\n')


# 12. 성별/종별 교차 막대그래프
plt.figure(figsize=(6,4))
ax = sns.countplot(x='species', hue='sex', data=df)
plt.title('종별/성별 펭귄 개수(교차)', fontproperties=fontprop)
ax.set_xlabel(ax.get_xlabel(), fontproperties=fontprop)
ax.set_ylabel(ax.get_ylabel(), fontproperties=fontprop)
for label in ax.get_xticklabels():
    label.set_fontproperties(fontprop)
for label in ax.get_yticklabels():
    label.set_fontproperties(fontprop)
plt.savefig('figures/species_sex_count.png')
plt.close()
plot_info.append('### 종별/성별 펭귄 개수(교차)\n![](figures/species_sex_count.png)\n')

# 마크다운 파일에 그래프 정보 추가
with open('penguins_analysis.md', 'a', encoding='utf-8') as f:
    f.write('\n'.join(plot_info))

# 교차표 및 피봇테이블 생성 및 마크다운 저장
cross_info = []
cross_info.append('\n## 교차표 및 피봇테이블\n')

# 1. 종별/성별 교차표
cross1 = pd.crosstab(df['species'], df['sex'])
cross_info.append('### 종별/성별 교차표\n')
cross_info.append(cross1.to_markdown())

# 2. 섬별/성별 교차표
cross2 = pd.crosstab(df['island'], df['sex'])
cross_info.append('\n### 섬별/성별 교차표\n')
cross_info.append(cross2.to_markdown())

# 3. 종별/성별 평균 체중 피봇테이블
pivot1 = pd.pivot_table(df, values='body_mass_g', index='species', columns='sex', aggfunc='mean')
cross_info.append('\n### 종별/성별 평균 체중 피봇테이블\n')
cross_info.append(pivot1.to_markdown())

# 4. 섬별/성별 평균 부리길이 피봇테이블
pivot2 = pd.pivot_table(df, values='bill_length_mm', index='island', columns='sex', aggfunc='mean')
cross_info.append('\n### 섬별/성별 평균 부리길이 피봇테이블\n')
cross_info.append(pivot2.to_markdown())

with open('penguins_analysis.md', 'a', encoding='utf-8') as f:
    f.write('\n'.join(cross_info))
