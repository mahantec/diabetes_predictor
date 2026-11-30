from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

import joblib
import pandas as pd


FEATURE_COLUMNS = [
    "gender",
    "age",
    "hypertension",
    "heart_disease",
    "smoking_history",
    "bmi",
    "HbA1c_level",
    "blood_glucose_level",
]


class DiabetesPredictorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("پیش‌بینی دیابت")
        self.root.geometry("650x440")
        self.root.resizable(False, False)
        self.root.option_add("*Font", "Tahoma 11")
        self.root.configure(padx=18, pady=16)
        self.variables = {}
        self.model_bundle = None
        self.result_text = tk.StringVar(value="")
        self.load_model()
        self.create_widgets()

    def load_model(self):
        model_path = Path(__file__).resolve().with_name("diabetes_model.joblib")
        try:
            self.model_bundle = joblib.load(model_path)
        except Exception:
            self.model_bundle = None

    def create_widgets(self):
        form = ttk.Frame(self.root)
        form.pack(fill="x", expand=True, pady=(0, 12))
        form.columnconfigure(1, weight=1)
        form.columnconfigure(3, weight=1)

        fields = [
            ("سن", "age", "entry", None),
            ("جنسیت", "gender", "combo", ["Female", "Male", "Other"]),
            ("فشارخون بالا", "hypertension", "combo", ["خیر", "بله"]),
            ("بیماری قلبی", "heart_disease", "combo", ["خیر", "بله"]),
            ("سابقهٔ سیگار", "smoking_history", "combo", ["never", "No Info", "current", "former", "ever", "not current"]),
            ("شاخص تودهٔ بدنی (BMI)", "bmi", "entry", None),
            ("HbA1c", "HbA1c_level", "entry", None),
            ("قند خون", "blood_glucose_level", "entry", None),
        ]
        for index, (label, key, kind, choices) in enumerate(fields):
            row = index // 2
            side = index % 2
            label_column = side * 2
            control_column = label_column + 1
            ttk.Label(form, text=label, anchor="e").grid(row=row, column=label_column, sticky="e", padx=(8, 6), pady=12)
            variable = tk.StringVar(value="")
            self.variables[key] = variable
            if kind == "combo":
                widget = ttk.Combobox(form, textvariable=variable, values=choices, state="readonly", justify="right", width=18)
            else:
                widget = ttk.Entry(form, textvariable=variable, justify="right", width=20)
            widget.grid(row=row, column=control_column, sticky="ew", padx=(4, 14), pady=12)

        self.predict_button = ttk.Button(self.root, text="پیش‌بینی", command=self.predict)
        self.predict_button.pack(pady=(0, 14))
        if not self.model_bundle:
            self.predict_button.configure(state="disabled")
            self.result_text.set("فایل مدل کنار برنامه پیدا نشد.")
        result_label = ttk.Label(self.root, textvariable=self.result_text, font=("Tahoma", 16, "bold"), anchor="center")
        result_label.pack(fill="x", pady=(2, 12))
        ttk.Label(self.root, text="این پیش‌بینی، تشخیص پزشکی نیست.", anchor="center", foreground="#777777").pack(fill="x")

    def predict(self):
        try:
            age = float(self.variables["age"].get())
            bmi = float(self.variables["bmi"].get())
            hba1c = float(self.variables["HbA1c_level"].get())
            glucose = float(self.variables["blood_glucose_level"].get())
            gender = self.variables["gender"].get()
            smoking = self.variables["smoking_history"].get()
            hypertension_text = self.variables["hypertension"].get()
            heart_disease_text = self.variables["heart_disease"].get()
            if not gender or not smoking or not hypertension_text or not heart_disease_text:
                raise ValueError
            row = pd.DataFrame([{
                "gender": gender,
                "age": age,
                "hypertension": 1 if hypertension_text == "بله" else 0,
                "heart_disease": 1 if heart_disease_text == "بله" else 0,
                "smoking_history": smoking,
                "bmi": bmi,
                "HbA1c_level": hba1c,
                "blood_glucose_level": glucose,
            }], columns=FEATURE_COLUMNS)
            probability = float(self.model_bundle["pipeline"].predict_proba(row)[0, 1])
            is_diabetic = probability >= float(self.model_bundle["threshold"])
            self.result_text.set("بیمار مبتلا است." if is_diabetic else "بیمار مبتلا نیست.")
        except (ValueError, TypeError):
            messagebox.showwarning("اطلاعات ناقص", "همهٔ اطلاعات را به‌درستی وارد کنید.")
        except Exception as error:
            messagebox.showerror("خطا", str(error))


def main():
    root = tk.Tk()
    DiabetesPredictorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
