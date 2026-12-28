# specdens-lab

Census exact (Fraction, thư viện chuẩn thuần) về **mật độ phổ
A(k, ω) so với phổ dải (band spectrum)**: khi electron tương tác
mạnh, "mức năng lượng sắc nét theo k" của lý thuyết dải sách giáo
khoa được thay bằng mật độ phổ có tắt dần (damping), trọng lượng
hạt giả (quasiparticle residue Z) và trọng lượng không kết hợp
(incoherent). Lab đo chính xác trên mô hình đồ chơi: cực nguyên tử
Hubbard và sum rule, chuyển trọng lượng sang hai dải Hubbard khi U
tăng, vách kim loại–điện môi ở mức Fermi, ngưỡng phân giải hai cực
dưới mở rộng Lorentzian (kiểu ARPES), phụ thuộc k bị xoá ra sao,
census cấu hình spin, moment của dải không tương tác, và dimer
Hubbard hai site.

> **English summary.** Exact-arithmetic toy census of spectral
> densities vs band spectra, inspired only by the abstract of
> arXiv:2612.40171. Atomic Hubbard poles split weight 1/2–1/2 at half
> filling with variance U²/4; a three-pole ansatz (Z at 0, Hubbard
> bands at ±U/2) shows pi·A(0) collapsing by a factor 113.6 when Z
> hits 0; two poles resolve under Lorentzian broadening iff
> U > 2η/√3; Hubbard-I Fermi-level weight loses its k-dependence
> (ratio 1601 → 1.0007 as U grows); band moments are central binomial
> coefficients 1, 2, 6, 20, 70. Standard library only.

## Nguồn cảm hứng và giới hạn

Chỉ đọc abstract của arXiv:2612.40171, "From band spectra to
spectral densities: an elementary introduction to the modern picture
of electrons in solids, with a simple model of metallic hydrogen"
(Michael V. Sadovskii; nộp 24/12/2026): lý thuyết dải sách giáo
khoa và cấu trúc dải Kohn–Sham của DFT mô tả electron bằng đường
tán sắc sắc nét theo quasimomentum; electron tương tác cần ngôn ngữ
rộng hơn với vật cơ bản là mật độ phổ A(k, ω), cùng các khái niệm
tắt dần, residue hạt giả, trạng thái không kết hợp và bản đồ phổ —
cũng là ngôn ngữ của ARPES. Minh hoạ chính là mô hình tối thiểu của
hydro kim loại nguyên tử: electron trong thế proton chắn trên mạng,
cộng đẩy Hubbard cục bộ U, xử lý bằng DMFT; khi U tăng, dải quen
thuộc biến thành dải hạt giả hẹp dần và hai dải Hubbard, cuối cùng
kim loại thành điện môi. Mô hình là phòng thí nghiệm lý thuyết,
không phải dự đoán cho hydro thật.

Lab này **không** tái lập DMFT, mô hình hydro, hay số đo gốc. Nó tự
hình thức hoá các mô hình đồ chơi nhỏ mà trọng lượng phổ, moment,
sum rule và hiệu ứng mở rộng tính exact bằng Fraction: giới hạn
nguyên tử Hubbard, ansatz ba cực Z + hai dải Hubbard (Z = 1 −
(U/Uc)² kiểu Brinkman–Rice, là giả định của lab), Green function
kiểu Hubbard-I ở mức Fermi, census cấu hình 4 site, moment dải qua
đếm đường đi đóng, dimer Hubbard (float ở chỗ có căn, ghi rõ).

## Phát hiện chính (exact)

- **Giới hạn nguyên tử: phổ tách đôi, trọng lượng theo độ đầy**.
  Một spin có hai cực ε (trọng lượng 1 − n↓) và ε + U (trọng lượng
  n↓). Ở nửa đầy, hai cực chia đều 1/2–1/2; M0 = 1 và M1 = ε +
  U·n/2 đúng mọi độ đầy (sum rule), nhưng phương sai phổ U²·p(1−p)
  với p = n/2 đạt cực đại U²/4 đúng ở nửa đầy và bằng 0 ở n = 0
  hay n = 2 — tách Hubbard chỉ "nhìn thấy" khi có cả electron lẫn
  lỗ trống để va chạm.
- **Chuyển trọng lượng ba cực và vách Mott**: với Z = 1 − (U/8)²,
  U = 4 còn Z = 3/4 và mỗi dải Hubbard 1/8; U = 6 Z = 7/16, mỗi
  dải 9/32; U = 8 Z = 0, toàn bộ trọng lượng ở ±4, khe hỗ trợ
  (support gap) nhảy 0 → 4. M2 = (1−Z)U²/4 tăng 0 → 1 → 81/16 → 16:
  phổ rộng ra đúng lúc nó mất cực trung tâm.
- **Mở rộng che vách, nhưng không xoá**: π·A_η(0) với η = 1/4 giảm
  êm 4 (U=0) → 64/17 (U=2) → 196/65 (U=4) → 256/145 ≈ 1,77 (U=6),
  rồi sụp xuống 4/257 ≈ 0,0156 ở U = 8 — hệ số 113,6 trong một
  bước, phần còn lại chỉ là đuôi Lorentzian của hai dải Hubbard.
  Đo ở độ phân giải hữu hạn, "kim loại" và "điện môi" khác nhau
  hơn hai bậc độ lớn ngay cả khi khe thật bị mở rộng lấp một phần.
- **Ngưỡng phân giải hai cực**: hai cực ±U/2 dưới mở rộng η chỉ
  hiện thung lũng ở 0 khi U > 2η/√3 ≈ 1,155η. U/η = 1: tỉ lệ
  thung lũng/đỉnh = 16/15 > 1 (một đỉnh duy nhất, tưởng là một
  dải); U/η = 3/2: 416/425 (vừa tách); U/η = 2: 5/6; U/η = 4:
  17/45. Dưới ngưỡng, ARPES đồ chơi báo "một dải rộng" cho một phổ
  hai cực thật.
- **Hubbard-I xoá bản đồ k ở mức Fermi**: −Im G_k(iη), η = 1/10:
  U = 0 tỉ lệ ε_k=0 so ε_k=4 là 1601 (đỉnh sắc đúng mặt Fermi);
  U = 2 cực ε_k=0 bị nén 10 → 10/101 (×101); U = 8 tỉ lệ còn
  ≈ 1,0007 — trọng lượng mức Fermi gần như không còn biết k ở đâu,
  đúng tinh thần "bản đồ phổ mất tán sắc" khi tương tác mạnh. Cực
  Hubbard-I ở ε_k=2: U=2 cho (−0,414; 0,146)/(2,414; 0,854),
  U=8 cho (−3,123; 0,379)/(5,123; 0,621) — trọng lượng san đều dần
  về 1/2–1/2 (float).
- **Census cấu hình 4 site**: 256 trạng thái tích, 70 trạng thái
  nửa đầy: D = 0 (không chiếm đôi) chỉ 16, D = 1 có 48, D = 2 có
  6; ⟨D⟩ = 6/7. Sector Sz = 0: 36 trạng thái, ⟨D⟩ = 1 đúng. Trạng
  thái "mỗi site một electron" kiểu Mott chỉ là thiểu số 16/70
  của không gian nửa đầy — U phải trả giá entropy để chọn chúng.
- **Moment dải không tương tác = hệ số nhị thức trung tâm**: vòng
  C₆₄, M_{2m}/t^{2m} = 1, 2, 6, 20, 70 (đếm đường đi đóng), moment
  lẻ = 0 (hai phía). Vòng nhỏ C₄ quấn quanh: M4 = 8, M6 = 32,
  M8 = 128 thay vì 6/20/70 — phổ hữu hạn tự "rộng" giả. M2 dải
  2t² bằng M2 nguyên tử U²/4 tại U ≈ 2,83t: thang tương tác mà
  tách Hubbard thắng bề rộng dải.
- **Dimer Hubbard (float)**: E0 = −2 (U=0) → −0,828 (U=4) → −0,246
  (U=16, tiệm cận siêu trao đổi −4t²/U = −0,25); chiếm đôi tổng
  1/2 → 0,146 → 0,0149. Khe singlet–triplet = |E0| co theo 1/U:
  điện môi Mott đồ chơi vẫn giữ thang năng lượng spin nhỏ.
- **Đuôi tắt dần nặng**: cực Lorentzian Γ = 1 chỉ giữ 1/2 trọng
  lượng trong [−1, 1]; Γ = 1/4 giữ 0,844; Γ = 0,05 giữ 0,968.
  "Đỉnh sắc" Γ = 1/4 vẫn rò 15,6% trọng lượng ra ngoài cửa sổ ±1 —
  trọng lượng không kết hợp một phần là đuôi của chính đỉnh kết hợp.
- **Residue từ độ dốc self-energy**: Z = 1/(1 − dΣ/dω): dốc −1/3 →
  Z = 3/4 (khối lượng hiệu dụng ×4/3), −1 → 1/2, −3 → 1/4, −9 →
  1/10. Dải hạt giả hẹp đúng hệ số Z so dải gốc trong ansatz này.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 17 test
python3 benchmarks/run_benchmarks.py       # 11 bảng census
```

Thư viện chuẩn thuần (fractions, itertools, math), không phụ thuộc
ngoài. Benchmark chạy ~0,1 giây.

## Việc tiếp theo gợi ý

- Đọc toàn văn để đối chiếu cách bài gốc giới thiệu DMFT, tham số
  mô hình hydro và thang U chuyển kim loại–điện môi.
- DMFT đồ chơi tự nhất quán: tạp chất một site + tắm rời rạc hữu
  hạn, lặp Green function exact hữu tỉ theo lưới ω Matsubara.
- Mật độ phổ k-phân giải trên lưới vuông: census ε_k theo điểm đặc
  biệt hữu tỉ, bản đồ A(k, 0) hai chiều theo U và η.
- Tiếp tục giải tích (analytic continuation) đồ chơi: khôi phục hai
  cực từ dữ liệu Matsubara nhiễu, đo độ không duy nhất exact.
- Nhiệt độ hữu hạn: trọng lượng cực nguyên tử theo phân bố Fermi
  hữu tỉ, census T × n.
