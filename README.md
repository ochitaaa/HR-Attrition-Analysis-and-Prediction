# HR Attrition Analysis and Prediction

## Project Overview
Proyek ini bertujuan untuk membantu departemen _Human Resources_ (HR) dalam mengidentifikasi karyawan yang berisiko mengalami _attrition_ menggunakan pendekatan analisis data dan model _machine learning_.

Melalui eksplorasi data karyawan, visualisasi interaktif dalam bentuk _business dashboard_, serta pengembangan model prediksi, proyek ini diharapkan dapat mendukung pengambilan keputusan strategis HR secara lebih tepat dan berbasis data.

## Business Understanding

Walaupun telah menjadi perusahaan yang cukup besar, Jaya Jaya Maju masih mengalami tantangan dalam pengelolaan sumber daya manusia. Hal ini berdampak pada tingginya attrition rate yang mencapai 16.9%, yang berpotensi meningkatkan biaya rekrutmen dan menurunkan produktivitas organisasi.

Untuk mengatasi masalah ini, diperlukan analisis mendalam guna mengidentifikasi faktor-faktor utama yang mendorong karyawan mengundurkan diri. Hasil analisis tersebut akan dikemas dalam bentuk _business dashboard_ yang dapat membantu departemen HR dalam memantau risiko _attrition_ secara _real time_ dan merancang strategi retensi yang tepat sasaran.

### Permasalahan Bisnis

Berikut permasalahan bisnis yang akan diselesaikan:
1. Tingginya tingkat _attrition_ karyawan yaitu sebesar 16.9%.
2. Tidak adanya alat bantu visual yang dapat membantu departemen HR dalam melihat faktor penyebab _attrition_.
3. Kurangnya pemahaman dan pemantauan tentang faktor pendorong utama _attrition_ karyawan, baik dari segi demografi, tekanan waktu dan pekerjaan, gaji yang kurang adil dan sepadan, serta pengaruh lingkungan kerja.
4. Tidak adanya alat pantau prediksi _attrition_ untuk mengidentifikasi karyawan berisiko tinggi resign.

### Cakupan Proyek

Cakupan proyek yang akan dikerjakan meliputi:
1. Analisis dan pembersihan terhadap dataset karyawan untuk mengidentifikasi pola dan faktor yang berkorelasi dengan keputusan keluar.
2. Pembuatan _business dashboard_ menggunakan Looker Studio untuk memahami beberapa faktor pengaruh terhadap risiko tingkat attrition yang meliputi:
   - Faktor demografi (usia, jenis kelamin, status perkawinan, dan pendidikan).
   - Pekerjaan dan departemen karyawan.
   - Pengaruh pendapatan serta gaji yang dihasilkan karyawan.
   - Progres karir dan lingkungan kerja yang ada.
3. Memberikan rekomendasi _action items_ yang dapat dilakukan.
4. Membuat alat bantu prediksi dengan menggunakan _machine learning_, dan menghasilkan daftar karyawan yang berisiko tinggi serta dengan probabilitasnya. 

### Metodologi
Tahapan analisis dan pemodelan yang dilakukan meliputi:
- Pembersihan dan praproses data.
- _Encoding_ variabel kategorikal menggunakan _Label Encoder_.
- Pembagian data menjadi data latih dan data uji.
- Pelatihan model klasifikasi menggunakan _Random Forest_.
- Evaluasi model menggunakan ROC-AUC dan _Classification Report_.

### Persiapan

#### Sumber Data: [Jaya Jaya Maju](https://github.com/dicodingacademy/dicoding_dataset/tree/main/employee)

#### Setup Environment

##### 1. Opsi 1 : Menggunakan Anaconda
```bash
conda create --name main-ds python=3.9
conda activate main-ds
pip install -r requirements.txt
```

##### 2. Opsi 2 : Menggunakan Shell/Terminal
```bash
pip install pipenv
pipenv --python 3.9
pipenv install -r requirements.txt
pipenv shell
```

#### Menjalankan Model Prediksi

Model _machine learning_ yang telah dilatih akan disimpan sebagai `model.pkl` bersama dengan artefak pendukung yaitu `feature_names.pkl` dan `label_encoders.pkl`. Untuk melakukan prediksi terhadap data karyawan baru, ikuti langkah berikut:

1. Periksa file berikut yang akan digunakan ada dalam folder:
   - `prediction.py` sebagai skrip untuk menjalankan prediksi.
   - `model.pkl` sebagai model yang sudah dilatih.
   - `feature_names.pkl` sebagai daftar fitur yang digunakan.
   - `label_encoders.pkl` sebagai encoder untuk variabel kategorikal.
   - `cleaned_employee_data.csv` sebagai data karyawan yang akan diprediksi.

2. Jalankan prediksi via terminal
```bash
python prediction.py
```
3. Hasil prediksi akan tersimpan dalam file `attrition_predictions.csv`.
   File tersebut berisi:
   - `EmployeeId` yaitu ID karyawan.
   - `Attrition_Prediction` yaitu prediksi karyawan keluar atau tidak ("Yes" atau "No").
   - `Attrition_Probability` yaitu probabilitas karyawan keluar.

Model prediksi ini berfungsi sebagai sistem peringatan dini (_early warning system_) bagi departemen HR untuk mengidentifikasi karyawan berisiko tinggi resign sehingga intervensi
preventif dapat dilakukan lebih awal.

## Business Dashboard

Untuk membantu departemen _Human Resources_ dalam memahami faktor-faktor utama yang mendorong tingginya tingkat _attrition_ karyawan, dibuatlah sebuah _business dashboard_. Akses _dashboard_ lengkap dapat dilihat melalui : [Business Dashboard](https://lookerstudio.google.com/reporting/003241ab-43d9-49fb-9b5c-1287f2256e6f).

_Dashboard_ terdiri dari 4 halaman yang mengeksplorasi dimensi demografi, lingkungan kerja, kompensasi, dan perkembangan karier.

### 1. Overview and Demographics
Halaman ini memberikan gambaran umum mengenai tingkat _attrition_ karyawan, terlihat bahwa 16.9% dari total karyawan memilih untuk _resign_. Pola demografis menunjukkan dua kelompok usia paling rentan _resign_ yaitu karyawan muda (usia 18–21 tahun) dan paruh baya (usia 33–36 tahun). Kemudian, karyawan dengan pendidikan _Bachelor_ menjadi kelompok dengan jumlah _resign_ tertinggi. Analisis jenis kelamin dan status perkawinan menunjukkan bahwa karyawan laki-laki yang belum menikah memiliki risiko _resign_ paling tinggi.

![Dashboard 1](Dashboard/Dashboard_1.png)

### 2. Role & Department Insights
Pada halaman ini, kita melihat bahwa Sales Executive, Research Scientist, dan Laboratory Technician merupakan pekerjaan dengan tingkat _attrition_ tertinggi. Lembur juga terbukti menjadi faktor signifikan, karyawan yang bekerja lembur memiliki tingkat _resign_ sebesar 9.26%, dibandingkan 7.66% pada karyawan tanpa lembur. Selain itu, frekuensi perjalanan bisnis juga berkorelasi positif dengan _attrition_, yaitu semakin sering bepergian, semakin tinggi potensi _resign_.

![Dashboard 2](Dashboard/Dashboard_2.png)

### 3. Compensation Analysis
Halaman ketiga berfokus pada aspek kompensasi, rata-rata gaji bulanan karyawan yang memilih untuk _resign_ jauh lebih rendah ($4.87K) dibandingkan yang bertahan yaitu $6.98K. Selain itu, karyawan dengan kenaikan gaji rendah atau tanpa opsi saham menunjukkan tingkat _attrition_ yang jauh lebih tinggi. Kemudian, berdasarkan kisaran gaji per jam menunjukkan bahwa karyawan dengan gaji per jam terendah yaitu di bawah Q1 memiliki risiko _resign_ paling rendah (3.69%). Berbanding terbalik dengan karyawan yang berada di kisaran _Lower-Mid_ (Q1–Q2) yang memiliki risiko _resign_ tertinggi (5.2%).

![Dashboard 3](Dashboard/Dashboard_3.png)

### 4. Career Progression & Satisfaction
Halaman terakhir berfokus pada faktor karir dan kepuasan kerja. Karyawan baru dengan masa kerja kurang dari 1 tahun memiliki risiko _resign_ tertinggi. Kemudian, tidak adanya promosi dalam lebih dari 3 tahun bekerja juga dapat meningkatkan risiko _resign_. Selain itu, linkungan kerja yang kurang mendukung juga dapat menjadi faktor attrition yang perlu diwaspadai. Terakhir, istilah "_Work-Life Balance_" juga merupakan faktor pengaruh paling kuat, karyawan dengan keseimbangan hidup kerja yang rendah memiliki risiko _resign_ yang paling tinggi dibandingkan dengan karyawan yang memiliki keseimbangan hidup kerja yang biasa maupun baik.

![Dashboard 4](Dashboard/Dashboard_4.png)

## Conclusion

Berdasarkan analisis _dashboard_ yang telah dibuat, faktor utama yang mendorong tingginya tingkat _attrition_ karyawan adalah:
- Karyawan dengan usia muda yaitu 18-21 tahun memiliki risiko _resign_ yang tinggi terutama pada karyawan laki-laki yang belum menikah membuktikan bahwa adanya kebutuhan intervensi spesifik dalam proses adaptasi kerja.
- Lembur berlebihan dan pekerjaan seperti Sales Executive dan Laboratory Technician serta frekuensi perjalanan bisnis yang tinggi juga menjadi faktor penyebab tingkat _attrition_ yang tinggi.
- Gaji yang rendah serta kompensasi yang tidak kompetitif berdasrakan jam kerjanya, terutama di kelompok karyawan dengan gaji menengah bawah (_Lower-Mid_) memiliki risiko _resign_ yang tinggi
- Masa kerja pendek yaitu dibawah 1 tahun dan kurangnya promosi dalam jangka diatas 3 tahun menjadi pemicu _resign_.
- _Work-Life Balance_ serta lingkungan kerja yang rendah memiliki dampak paling besar terhadap pengunduran karyawan.

### Rekomendasi Action Items

Beberapa rekomendasi _action items_ yang harus dilakukan perusahaan guna menyelesaikan permasalahan atau mencapai target mereka.

- Evaluasi beban kerja dan jam lembur pada pekerjaan _high-risk_ seperti Sales Executive, Laboratory Technician.
- Audit gaji dan insentif untuk kelompok _Lower-Mid_.
- Perkuat program _onboarding_ dan _mentoring_ untuk karyawan baru.
- Lakukan survey _Work-Life Balance_ dan implementasikan solusi fleksibilitas kerja.
