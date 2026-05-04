from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

# Crear presentación
prs = Presentation()
slide_width = prs.slide_width
slide_height = prs.slide_height

# Fuente tipo código
code_font = "Consolas"

# Colores estilo Python
bg_color = RGBColor(30, 30, 30)  # fondo oscuro
text_color = RGBColor(0, 255, 0)  # verde neón para código

# Función para agregar una diapositiva con fondo oscuro y texto estilo código
def add_code_slide(title_text, code_lines):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Layout en blanco

    # Fondo de la diapositiva
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = bg_color

    # Título (opcional estilo código)
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), slide_width - Inches(1), Inches(1))
    tf_title = title_box.text_frame
    p = tf_title.add_paragraph()
    p.text = title_text
    p.font.name = code_font
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 0)  # Amarillo
    p.alignment = PP_ALIGN.LEFT

    # Contenido estilo código
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), slide_width - Inches(1), slide_height - Inches(1.5))
    tf = code_box.text_frame
    for line in code_lines:
        p = tf.add_paragraph()
        p.text = line
        p.font.name = code_font
        p.font.size = Pt(20)
        p.font.color.rgb = text_color
        p.alignment = PP_ALIGN.LEFT

# Diapositivas con contenido
add_code_slide("print(\"Bienvenidos a Programación I\")", [
    "profesor = \"Vinko Antonio\"",
    "materia = \"Programación I con Laboratorio\"",
    "print(\"Profesor:\", profesor)",
])

add_code_slide("def presentacion():", [
    "    nombre = \"Vinko Antonio\"",
    "    profesion = \"Ingeniero en Software\"",
    "    motivacion = \"Me apasiona enseñar programación desde cero.\"",
    "    print(nombre, profesion, motivacion)"
])

add_code_slide("print(\"¿Qué es un lenguaje de programación?\")", [
    "lenguaje = \"Conjunto de instrucciones para comunicarse con la computadora\"",
    "print(lenguaje)"
])

add_code_slide("Ejemplo: Área de un rectángulo", [
    "base = float(input(\"Ingresa la base: \"))",
    "altura = float(input(\"Ingresa la altura: \"))",
    "area = base * altura",
    "print(\"El área es:\", area)"
])

add_code_slide("Ejercicio propuesto", [
    "# Leer 3 calificaciones y calcular promedio",
    "cal1 = float(input(\"Calificación 1: \"))",
    "cal2 = float(input(\"Calificación 2: \"))",
    "cal3 = float(input(\"Calificación 3: \"))",
    "promedio = (cal1 + cal2 + cal3) / 3",
    "if promedio >= 70:",
    "    print(\"Aprobaste\")",
    "else:",
    "    print(\"Reprobaste\")"
])

add_code_slide("print(\"Resumen del día\")", [
    "temas = [\"Algoritmo\", \"Pseudocódigo\", \"Operandos\", \"Operadores\", \"Asignación\"]",
    "for tema in temas:",
    "    print(\"-\", tema)"
])

# Guardar presentación
pptx_path = "/mnt/data/Clase_Modelo_Estilo_Codigo.pptx"
prs.save(pptx_path)

pptx_path
