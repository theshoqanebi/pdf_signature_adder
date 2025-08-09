import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from pdf_signer import add_image_to_pdf

selected_image_path = None
dropped_files = []

def select_image():
    global selected_image_path
    file_path = filedialog.askopenfilename(
        title="Select Sign Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")]
    )
    if file_path:
        selected_image_path = file_path
        image_label.configure(text=f"Selected Image: {os.path.basename(file_path)}")
        update_sign_button_state()

def on_drop(event):
    global dropped_files
    files = root.tk.splitlist(event.data)
    new_files = []
    for file_path in files:
        file_path = file_path.strip('{}')
        if file_path.lower().endswith(".pdf"):
            if file_path not in dropped_files:
                dropped_files.append(file_path)
                new_files.append(file_path)
        else:
            messagebox.showwarning("Invalid File", f"Skipping non-PDF file: {file_path}")
    if new_files:
        dropped_label.configure(text=f"{len(dropped_files)} PDF file(s) ready to sign.")
        update_sign_button_state()

def update_sign_button_state():
    if selected_image_path and dropped_files:
        sign_button.configure(state="normal")
    else:
        sign_button.configure(state="disabled")

def sign_all_files():
    try:
        page_number = int(page_entry.get())
        if page_number < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Page", "Please enter a valid page number.")
        return

    position = position_var.get()
    try:
        margins = {
            "top": float(margin_top.get()),
            "left": float(margin_left.get()),
            "bottom": float(margin_bottom.get()),
            "right": float(margin_right.get())
        }
    except ValueError:
        messagebox.showerror("Invalid Margins", "Please enter numeric values for margins.")
        return

    failed_files = []
    signed_files = []

    for pdf_path in dropped_files:
        try:
            result_path = add_image_to_pdf(
                pdf_path,
                selected_image_path,
                page_number=page_number,
                img_width=150,
                img_height=150,
                position=position,
                margins=margins
            )
            if result_path:
                signed_files.append(result_path)
            else:
                failed_files.append(pdf_path)
        except Exception as e:
            failed_files.append(pdf_path)
            print(f"Error signing {pdf_path}: {e}")

    msg = ""
    if signed_files:
        msg += f"Signed {len(signed_files)} file(s) successfully.\n"
    if failed_files:
        msg += f"Failed or skipped {len(failed_files)} file(s).\n"
    messagebox.showinfo("Signing Result", msg.strip())
    dropped_files.clear()
    drop_label.configure(text="Drop PDF files here to sign")
    update_sign_button_state()

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

root = TkinterDnD.Tk()
root.title("PDF Signature Adder")
root.resizable(False, False)
root.geometry("550x560")
root.configure(bg="#2b2b2b")

main_frame = ctk.CTkFrame(root, fg_color="#2b2b2b")
main_frame.pack(padx=15, pady=15, fill="both", expand=True)

select_image_btn = ctk.CTkButton(main_frame, text="Select Sign Image", command=select_image)
select_image_btn.pack(pady=(0, 10))

image_label = ctk.CTkLabel(main_frame, text="No image selected", text_color="#007AFF")
image_label.pack(pady=(0, 15))

frame_page = ctk.CTkFrame(main_frame)
frame_page.pack(pady=5, fill="x")

page_label = ctk.CTkLabel(frame_page, text="Sign Page:")
page_label.pack(side="left", padx=(10,5), pady=5)

page_entry = ctk.CTkEntry(frame_page, width=60)
page_entry.insert(0, "1")
page_entry.pack(side="left", pady=5)

frame_pos = ctk.CTkFrame(main_frame)
frame_pos.pack(pady=10, fill="x")

position_label = ctk.CTkLabel(frame_pos, text="Position:")
position_label.pack(side="left", padx=(10,5), pady=5)

position_var = ctk.StringVar(value="bottom_right")
position_combobox = ctk.CTkComboBox(
    frame_pos,
    values=["top_left", "top_right", "bottom_left", "bottom_right"],
    variable=position_var,
    width=150
)
position_combobox.pack(side="left", pady=5)

frame_margins = ctk.CTkFrame(main_frame)
frame_margins.pack(pady=10, fill="x")

margin_label = ctk.CTkLabel(frame_margins, text="Margins (points):")
margin_label.grid(row=0, column=0, columnspan=4, pady=(0,5), padx=10, sticky="w")

margin_top_label = ctk.CTkLabel(frame_margins, text="Top:")
margin_top_label.grid(row=1, column=0, padx=5, pady=5)
margin_top = ctk.CTkEntry(frame_margins, width=60)
margin_top.insert(0, "10")
margin_top.grid(row=1, column=1, padx=5, pady=5)

margin_left_label = ctk.CTkLabel(frame_margins, text="Left:")
margin_left_label.grid(row=1, column=2, padx=5, pady=5)
margin_left = ctk.CTkEntry(frame_margins, width=60)
margin_left.insert(0, "10")
margin_left.grid(row=1, column=3, padx=5, pady=5)

margin_bottom_label = ctk.CTkLabel(frame_margins, text="Bottom:")
margin_bottom_label.grid(row=2, column=0, padx=5, pady=5)
margin_bottom = ctk.CTkEntry(frame_margins, width=60)
margin_bottom.insert(0, "10")
margin_bottom.grid(row=2, column=1, padx=5, pady=5)

margin_right_label = ctk.CTkLabel(frame_margins, text="Right:")
margin_right_label.grid(row=2, column=2, padx=5, pady=5)
margin_right = ctk.CTkEntry(frame_margins, width=60)
margin_right.insert(0, "10")
margin_right.grid(row=2, column=3, padx=5, pady=5)

def on_drop_label_click(event):
    global dropped_files
    file_paths = filedialog.askopenfilenames(
        title="Select PDF files",
        filetypes=[("PDF Files", "*.pdf")]
    )
    new_files = []
    for file_path in file_paths:
        if file_path.lower().endswith(".pdf"):
            if file_path not in dropped_files:
                dropped_files.append(file_path)
                new_files.append(file_path)
    if new_files:
        drop_label.configure(text=f"{len(dropped_files)} PDF file(s) ready to sign.")
        update_sign_button_state()

drop_label = ctk.CTkLabel(
    main_frame,
    text="📄 Drop PDF files here to sign",
    width=450,
    height=120,
    fg_color="#212121",
    justify="center",
    corner_radius=10
)
drop_label.pack(pady=20)

drop_label.drop_target_register(DND_FILES)
drop_label.dnd_bind('<<Drop>>', on_drop)

drop_label.bind("<Button-1>", on_drop_label_click)

sign_button = ctk.CTkButton(main_frame, text="Sign", command=sign_all_files, state="disabled")
sign_button.pack(pady=10)

root.mainloop()
