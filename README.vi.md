# Template LaTeX HCMUT

[English](README.md) | **Tiếng Việt**

Template LaTeX cho báo cáo và slide ở Khoa Khoa học và Kỹ thuật Máy tính, Trường Đại học Bách khoa TP.HCM (HCMUT).

| Thư mục | Loại | File chính | Bản mẫu |
|---|---|---|---|
| `report-assignment/` | Báo cáo ngắn / bài tập lớn môn học (`article`, header và footer HCMUT ở mọi trang) | `template.tex` | `template.pdf` |
| `report-thesis/` | Báo cáo dài: báo cáo thực tập, đề cương luận văn, luận văn (`book`, tiếng Việt, trang bìa có khung, tiêu đề chương) | `main.tex` | `main.pdf` |
| `slides/` | Slide Beamer 16:9, nền HCMUT | `main.tex` | `main.pdf` |
| `annotate-plus/` | Package tô màu và chú thích từng phần công thức, đã load trong cả ba template | `demo.tex` | `demo.pdf` |

## Build

Cần TeX Live (hoặc MacTeX) có `vntex`.

```sh
# report-thesis và slides: output nằm trong out/ (cấu hình trong .latexmkrc)
cd report-thesis && latexmk main.tex
cd slides && latexmk main.tex

# report-assignment: output nằm cạnh template.tex
cd report-assignment && latexmk -pdf template.tex
```

Trên Overleaf: upload một thư mục, đặt main document là `main.tex` (hoặc `template.tex`).

## report-assignment

- Điền các chỗ `[...]`: tên môn ở footer, trang bìa, bảng phân công.
- Phần thân là khung, mỗi loại thành phần có một mẫu: định lý, công thức có chú thích, thuật toán (`algpseudocode`), code listing, hình, bảng, tài liệu tham khảo.
- `\subsubsubsection` cho tiêu đề cấp 4 (`1.1.1.a`).
- `listings` không đọc được chữ có dấu: code và comment trong `lstlisting` chỉ dùng ASCII.

## report-thesis

```
main.tex              preamble, bố cục trang, kiểu tiêu đề chương, thứ tự các phần
settings_custom.tex   package bổ sung, caption, khoảng cách đoạn
frontmatter/          trang bìa, lời cảm ơn, tóm tắt (VI/EN), lời cam đoan, từ viết tắt, lý lịch
chapter/ch1..ch5.tex  các chương
appendix/             phụ lục (nhãn "Phụ lục")
references/           refs.bib + IEEEtran.bst
Images/               hình (\graphicspath trỏ vào đây)
```

- Điền các chỗ `[...]` trong `frontmatter/titlepage.tex`, `acknowledgements.tex`, `commitment.tex`.
- Thêm hoặc bớt chương bằng `\include{chapter/chN}` trong `main.tex`. Nếu thêm một thư mục chứa file được `\include`, thêm tên thư mục đó vào danh sách trong `.latexmkrc`; file này tạo các thư mục tương ứng bên trong `out/`.
- Môi trường định lý (`proposition`, `lemma`, `definition`, `remark`) và từ khóa `algorithmic` đã là tiếng Việt.
- Trang lý lịch (`frontmatter/profile.tex`) chỉ cần cho luận văn; bỏ comment ở cuối `main.tex`.

## slides

- Sửa khối tiêu đề (`\title`, `\author`, `\institute`) ở đầu `main.tex`.
- Footer đếm số frame tới `\label{endmain}` ở slide chính cuối cùng; slide dự phòng sau `\appendix` không được đếm.
- Mỗi section mở bằng một frame mục lục; xóa khối `\AtBeginSection` để tắt.

## annotate-plus

Mọi template đều load `annotate-plus.sty` (mỗi thư mục có một bản copy để upload lên Overleaf vẫn chạy). Package tô màu từng thành phần của công thức và gắn nhãn, ngoặc, mũi tên vào đúng thành phần đó. Hướng dẫn kèm ví dụ: [`annotate-plus/README.vi.md`](annotate-plus/README.vi.md). Khi sửa package, sửa `annotate-plus/annotate-plus.sty` rồi copy vào ba thư mục template.
