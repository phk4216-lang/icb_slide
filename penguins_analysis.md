## 데이터셋 기본 정보

None


### 결측치 개수

species               0
island                0
bill_length_mm        2
bill_depth_mm         2
flipper_length_mm     2
body_mass_g           2
sex                  11
dtype: int64


### 기초 통계

       species  island  bill_length_mm  bill_depth_mm  flipper_length_mm  body_mass_g   sex
count      344     344      342.000000     342.000000         342.000000   342.000000   333
unique       3       3             NaN            NaN                NaN          NaN     2
top     Adelie  Biscoe             NaN            NaN                NaN          NaN  Male
freq       152     168             NaN            NaN                NaN          NaN   168
mean       NaN     NaN       43.921930      17.151170         200.915205  4201.754386   NaN
std        NaN     NaN        5.459584       1.974793          14.061714   801.954536   NaN
min        NaN     NaN       32.100000      13.100000         172.000000  2700.000000   NaN
25%        NaN     NaN       39.225000      15.600000         190.000000  3550.000000   NaN
50%        NaN     NaN       44.450000      17.300000         197.000000  4050.000000   NaN
75%        NaN     NaN       48.500000      18.700000         213.000000  4750.000000   NaN
max        NaN     NaN       59.600000      21.500000         231.000000  6300.000000   NaN
## 시각화 결과

### 펭귄 종별 개수
![](figures/species_count.png)

### 펭귄 성별 개수
![](figures/sex_count.png)

### 펭귄 서식 섬별 개수
![](figures/island_count.png)

### 종별 부리 길이(mm) 분포
![](figures/bill_length_by_species.png)

### 종별 부리 깊이(mm) 분포
![](figures/bill_depth_by_species.png)

### 종별 체중(g) 분포
![](figures/body_mass_by_species.png)

### 부리 길이(mm) 히스토그램
![](figures/bill_length_hist.png)

### 부리 깊이(mm) 히스토그램
![](figures/bill_depth_hist.png)

### 체중(g) 히스토그램
![](figures/body_mass_hist.png)

### 부리 길이(mm)와 부리 깊이(mm) 산점도
![](figures/bill_length_vs_depth.png)

### 체중(g)과 부리 길이(mm) 산점도
![](figures/body_mass_vs_bill_length.png)

### 종별/성별 펭귄 개수(교차)
![](figures/species_sex_count.png)

## 교차표 및 피봇테이블

### 종별/성별 교차표

| species   |   Female |   Male |
|:----------|---------:|-------:|
| Adelie    |       73 |     73 |
| Chinstrap |       34 |     34 |
| Gentoo    |       58 |     61 |

### 섬별/성별 교차표

| island    |   Female |   Male |
|:----------|---------:|-------:|
| Biscoe    |       80 |     83 |
| Dream     |       61 |     62 |
| Torgersen |       24 |     23 |

### 종별/성별 평균 체중 피봇테이블

| species   |   Female |    Male |
|:----------|---------:|--------:|
| Adelie    |  3368.84 | 4043.49 |
| Chinstrap |  3527.21 | 3938.97 |
| Gentoo    |  4679.74 | 5484.84 |

### 섬별/성별 평균 부리길이 피봇테이블

| island    |   Female |    Male |
|:----------|---------:|--------:|
| Biscoe    |  43.3075 | 47.1193 |
| Dream     |  42.2967 | 46.1161 |
| Torgersen |  37.5542 | 40.587  |