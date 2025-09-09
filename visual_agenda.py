import mysql.connector
from tkinter import *
from tkinter import ttk
from datetime import datetime, timedelta
import pytz
from tkinter import messagebox

# Configuración de la base de datos
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="agenda_podologia"
    )
    cursor = db.cursor()
except mysql.connector.Error as err:
    messagebox.showerror("Error", f"Error de base de datos: {err}")
    exit()

# Configuración de zona horaria
tz = pytz.timezone('America/Santiago')

# Crear la ventana principal
root = Tk()
root.title("Agenda Podología")

# Variable para controlar la actualización automática
auto_update_enabled = True

# Crear el frame de controles
control_frame = Frame(root)
control_frame.pack(fill='x')

# Selección de doctor
doctor_label = Label(control_frame, text="Doctor:")
doctor_label.pack(side='left')
doctor_var = StringVar(value='1')  # Default a Amelia
Amelia_radio = Radiobutton(control_frame, text="Amelia", variable=doctor_var, value='1')
Carolina_radio = Radiobutton(control_frame, text="Carolina", variable=doctor_var, value='2')
Amelia_radio.pack(side='left')
Carolina_radio.pack(side='left')

# Selección de fecha
date_label = Label(control_frame, text="Fecha:")
date_label.pack(side='left')
date_entry = Entry(control_frame, width=10)
date_entry.pack(side='left')
today = datetime.now(tz).date()
date_entry.insert(0, today.strftime('%Y-%m-%d'))

# Botones de navegación de fecha
prev_button = Button(control_frame, text="<<", command=lambda: change_date(-1))
prev_button.pack(side='left')
next_button = Button(control_frame, text=">>", command=lambda: change_date(1))
next_button.pack(side='left')
today_button = Button(control_frame, text="Hoy", command=lambda: set_today())
today_button.pack(side='left')
go_button = Button(control_frame, text="Ir", command=lambda: update_agenda())
go_button.pack(side='left')

# Funciones para cambiar fecha
def change_date(days):
    try:
        current_date = datetime.strptime(date_entry.get(), '%Y-%m-%d').date()
        new_date = current_date + timedelta(days=days)
        date_entry.delete(0, END)
        date_entry.insert(0, new_date.strftime('%Y-%m-%d'))
        update_agenda()
    except ValueError:
        messagebox.showerror("Error", "Formato de fecha inválido. Use AAAA-MM-DD")

def set_today():
    today = datetime.now(tz).date()
    date_entry.delete(0, END)
    date_entry.insert(0, today.strftime('%Y-%m-%d'))
    update_agenda()

def toggle_auto_update():
    global auto_update_enabled
    auto_update_enabled = auto_update_var.get()
    if auto_update_enabled:
        schedule_auto_update()

# Botón para activar/desactivar actualización automática
auto_update_var = BooleanVar(value=True)
auto_update_check = Checkbutton(control_frame, text="Auto-actualizar", variable=auto_update_var, 
                               command=toggle_auto_update)
auto_update_check.pack(side='left')

# Label para mostrar última actualización
last_update_label = Label(control_frame, text="Última actualización: --:--", fg="gray")
last_update_label.pack(side='right')

# Crear el notebook para las pestañas
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# Crear frames para cada pestaña
curacion_frame = Frame(notebook)
extraordinary_frame = Frame(notebook)
morning_frame = Frame(notebook)
afternoon_frame = Frame(notebook)
summary_frame = Frame(notebook)

notebook.add(curacion_frame, text='Citas de Curación')
notebook.add(extraordinary_frame, text='Extraordinarios')
notebook.add(morning_frame, text='Horario Mañana')
notebook.add(afternoon_frame, text='Horario Tarde')
notebook.add(summary_frame, text='Resumen')

# Crear Treeviews para cada sección
curacion_tree = ttk.Treeview(curacion_frame, columns=('ID', 'Hora', 'Paciente', 'Teléfono', 'Tipo', 'Estado'), show='headings')
curacion_tree.column('ID', width=0, stretch=NO)
curacion_tree.heading('Hora', text='Hora')
curacion_tree.heading('Paciente', text='Paciente')
curacion_tree.heading('Teléfono', text='Teléfono')
curacion_tree.heading('Tipo', text='Tipo')
curacion_tree.heading('Estado', text='Estado')
curacion_tree.pack(fill='both', expand=True)

extraordinary_tree = ttk.Treeview(extraordinary_frame, columns=('ID', 'Hora', 'Paciente', 'Teléfono', 'Tipo', 'Estado'), show='headings')
extraordinary_tree.column('ID', width=0, stretch=NO)
extraordinary_tree.heading('Hora', text='Hora')
extraordinary_tree.heading('Paciente', text='Paciente')
extraordinary_tree.heading('Teléfono', text='Teléfono')
extraordinary_tree.heading('Tipo', text='Tipo')
extraordinary_tree.heading('Estado', text='Estado')
extraordinary_tree.pack(fill='both', expand=True)

morning_tree = ttk.Treeview(morning_frame, columns=('ID', 'Hora', 'Paciente', 'Teléfono', 'Tipo', 'Estado'), show='headings')
morning_tree.column('ID', width=0, stretch=NO)
morning_tree.heading('Hora', text='Hora')
morning_tree.heading('Paciente', text='Paciente')
morning_tree.heading('Teléfono', text='Teléfono')
morning_tree.heading('Tipo', text='Tipo')
morning_tree.heading('Estado', text='Estado')
morning_tree.pack(fill='both', expand=True)

afternoon_tree = ttk.Treeview(afternoon_frame, columns=('ID', 'Hora', 'Paciente', 'Teléfono', 'Tipo', 'Estado'), show='headings')
afternoon_tree.column('ID', width=0, stretch=NO)
afternoon_tree.heading('Hora', text='Hora')
afternoon_tree.heading('Paciente', text='Paciente')
afternoon_tree.heading('Teléfono', text='Teléfono')
afternoon_tree.heading('Tipo', text='Estado')
afternoon_tree.heading('Estado', text='Estado')
afternoon_tree.pack(fill='both', expand=True)

# Crear etiquetas para el resumen
Label(summary_frame, text="Resumen del día").pack()
Label(summary_frame, text="Total Citas:").pack()
total_citas_label = Label(summary_frame, text="0")
total_citas_label.pack()
Label(summary_frame, text="Atendidos:").pack()
atendidos_label = Label(summary_frame, text="0")
atendidos_label.pack()
Label(summary_frame, text="En Espera:").pack()
en_espera_label = Label(summary_frame, text="0")
en_espera_label.pack()
Label(summary_frame, text="No Vino:").pack()
no_vino_label = Label(summary_frame, text="0")
no_vino_label.pack()
Label(summary_frame, text="Reagendado:").pack()
reagendado_label = Label(summary_frame, text="0")
reagendado_label.pack()
Label(summary_frame, text="Curaciones:").pack()
curaciones_label = Label(summary_frame, text="0")
curaciones_label.pack()
Label(summary_frame, text="Extraordinarios:").pack()
extraordinarios_label = Label(summary_frame, text="0")
extraordinarios_label.pack()
Label(summary_frame, text="Total Recaudado:").pack()
total_recaudado_label = Label(summary_frame, text="0")
total_recaudado_label.pack()

# Obtener estados de citas
cursor.execute("SELECT id_estado, nombre FROM estados_hora")
statuses = cursor.fetchall()
status_list = [status[1] for status in statuses]
status_dict = {status[1]: status[0] for status in statuses}

# Función para actualizar la agenda
def update_agenda():
    try:
        # Forzar reconexión en cada actualización para evitar problemas de caché
        global db, cursor
        try:
            # Cerrar conexión actual si existe
            if db.is_connected():
                cursor.close()
                db.close()
        except:
            pass
        
        # Crear nueva conexión
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="agenda_podologia",
            autocommit=True,  # Asegurar que se lean los cambios inmediatamente
            use_unicode=True,
            charset='utf8'
        )
        cursor = db.cursor()
        
        doctor_id = doctor_var.get()
        selected_date = date_entry.get()
        
        # Validar formato de fecha
        try:
            datetime.strptime(selected_date, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use AAAA-MM-DD")
            return
        
        # Limpiar árboles existentes
        for tree in [curacion_tree, extraordinary_tree, morning_tree, afternoon_tree]:
            for item in tree.get_children():
                tree.delete(item)
        
        # Verificar si es un día no laboral
        cursor.execute("SELECT COUNT(*) FROM dias_no_laborales WHERE fecha = %s", (selected_date,))
        result = cursor.fetchone()
        if result and result[0] > 0:
            # Solo mostrar mensaje la primera vez, no en actualizaciones automáticas
            if not hasattr(update_agenda, 'non_working_day_shown'):
                messagebox.showinfo("Información", "Este día no es laboral.")
                update_agenda.non_working_day_shown = True
            return
        else:
            # Reset the flag if it's a working day
            if hasattr(update_agenda, 'non_working_day_shown'):
                delattr(update_agenda, 'non_working_day_shown')
        
        # Obtener todas las citas con una consulta más específica
        query = """
        SELECT 
            c.id_cita,
            c.hora,
            CONCAT(COALESCE(p.nombre1, ''), ' ', COALESCE(p.nombre2, ''), ' ', COALESCE(p.apellido1, ''), ' ', COALESCE(p.apellido2, '')) AS nombre_paciente,
            COALESCE(p.telefono, '') as telefono,
            tc.nombre AS tipo_consulta,
            e.nombre AS estado_cita,
            COALESCE(c.precio, 0) as precio,
            tc.tipo_cita
        FROM 
            citas c
        JOIN 
            pacientes p ON c.id_paciente = p.id_paciente
        JOIN 
            tipos_consulta tc ON c.id_tipo_consulta = tc.id_tipo
        JOIN 
            estados_hora e ON c.id_estado = e.id_estado
        WHERE 
            c.id_doctor = %s AND c.fecha = %s
        ORDER BY 
            c.hora
        """
        cursor.execute(query, (doctor_id, selected_date))
        appointments = cursor.fetchall()
        
        # Debug: imprimir información con timestamp
        current_time = datetime.now(tz).strftime('%H:%M:%S')
        print(f"[{current_time}] Doctor ID: {doctor_id}, Fecha: {selected_date}")
        print(f"[{current_time}] Total citas encontradas: {len(appointments)}")
        if appointments:
            print(f"[{current_time}] Primeras 3 citas:")
            for i, appt in enumerate(appointments[:3]):
                print(f"  {i+1}: ID={appt[0]}, Hora={appt[1]}, Paciente={appt[2]}, Tipo={appt[4]}")
        else:
            print(f"[{current_time}] No se encontraron citas para esta fecha/doctor")
        
        # Categorizar citas usando el campo tipo_cita de la tabla tipos_consulta
        curacion_appts = [appt for appt in appointments if appt[7] == 'curacion']
        extraordinary_appts = [appt for appt in appointments if appt[7] in ('express', 'sobrecupo')]
        regular_appts = [appt for appt in appointments if appt[7] == 'normal']
        
        # Convertir timedelta a hora para clasificar mañana/tarde
        morning_appts = []
        afternoon_appts = []
        
        for appt in regular_appts:
            # Convertir timedelta a hora
            hora_timedelta = appt[1]
            total_seconds = int(hora_timedelta.total_seconds())
            hora = total_seconds // 3600  # Obtener horas
            
            if hora < 12:
                morning_appts.append(appt)
            elif hora >= 14:
                afternoon_appts.append(appt)
        
        # Insertar citas en los árboles (convertir timedelta a formato HH:MM)
        for appt in curacion_appts:
            hora_str = str(appt[1])  # Convertir timedelta a string
            curacion_tree.insert('', 'end', values=(appt[0], hora_str, appt[2], appt[3], appt[4], appt[5]))
        for appt in extraordinary_appts:
            hora_str = str(appt[1])
            extraordinary_tree.insert('', 'end', values=(appt[0], hora_str, appt[2], appt[3], appt[4], appt[5]))
        for appt in morning_appts:
            hora_str = str(appt[1])
            morning_tree.insert('', 'end', values=(appt[0], hora_str, appt[2], appt[3], appt[4], appt[5]))
        for appt in afternoon_appts:
            hora_str = str(appt[1])
            afternoon_tree.insert('', 'end', values=(appt[0], hora_str, appt[2], appt[3], appt[4], appt[5]))
        
        # Actualizar resumen
        total_citas = len(appointments)
        atendidos = sum(1 for appt in appointments if appt[5] == 'Atendido')
        en_espera = sum(1 for appt in appointments if appt[5] == 'En Espera')
        no_vino = sum(1 for appt in appointments if appt[5] == 'No Vino')
        reagendado = sum(1 for appt in appointments if appt[5] == 'Reagendado')
        curaciones = sum(1 for appt in appointments if appt[7] == 'curacion')
        extraordinarios = sum(1 for appt in appointments if appt[7] in ('express', 'sobrecupo'))
        total_recaudado = sum(appt[6] for appt in appointments if appt[6] is not None)
        
        total_citas_label.config(text=str(total_citas))
        atendidos_label.config(text=str(atendidos))
        en_espera_label.config(text=str(en_espera))
        no_vino_label.config(text=str(no_vino))
        reagendado_label.config(text=str(reagendado))
        curaciones_label.config(text=str(curaciones))
        extraordinarios_label.config(text=str(extraordinarios))
        total_recaudado_label.config(text=str(total_recaudado))
        
        # Actualizar label de última actualización
        now = datetime.now(tz)
        last_update_label.config(text=f"Última actualización: {now.strftime('%H:%M:%S')}")
        
    except mysql.connector.Error as err:
        print(f"[{datetime.now(tz).strftime('%H:%M:%S')}] Error de base de datos: {err}")
        # Mostrar error en la interfaz
        last_update_label.config(text=f"Error DB: {datetime.now(tz).strftime('%H:%M:%S')}", fg="red")
    except Exception as e:
        print(f"[{datetime.now(tz).strftime('%H:%M:%S')}] Error general: {e}")
        last_update_label.config(text=f"Error: {datetime.now(tz).strftime('%H:%M:%S')}", fg="red")

# Función para programar actualización automática
def schedule_auto_update():
    if auto_update_enabled:
        update_agenda()
        root.after(2000, schedule_auto_update)  # 2000 ms = 2 segundos

# Función para obtener la cita seleccionada
def get_selected_appointment():
    for tree in [curacion_tree, extraordinary_tree, morning_tree, afternoon_tree]:
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])
            return item['values'][0]  # id_cita
    return None

# Función para eliminar cita
def delete_appointment():
    id_cita = get_selected_appointment()
    if id_cita:
        if messagebox.askyesno("Confirmar", "¿Eliminar esta cita?"):
            try:
                query = "DELETE FROM citas WHERE id_cita = %s"
                cursor.execute(query, (id_cita,))
                db.commit()
                update_agenda()
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Error al eliminar cita: {err}")
    else:
        messagebox.showwarning("Atención", "Seleccione una cita para eliminar.")

# Función para cambiar estado
def change_status():
    id_cita = get_selected_appointment()
    new_status = status_var.get()
    if id_cita and new_status:
        id_estado = status_dict.get(new_status)
        if id_estado:
            try:
                query = "UPDATE citas SET id_estado = %s WHERE id_cita = %s"
                cursor.execute(query, (id_estado, id_cita))
                db.commit()
                update_agenda()
            except mysql.connector.Error as err:
                messagebox.showerror("Error", f"Error al cambiar estado: {err}")
        else:
            messagebox.showerror("Error", "Estado no encontrado.")
    else:
        messagebox.showwarning("Atención", "Seleccione una cita y un nuevo estado.")

# Crear frame de acciones
action_frame = Frame(root)
action_frame.pack(fill='x')

delete_button = Button(action_frame, text="Eliminar", command=delete_appointment)
delete_button.pack(side='left')

Label(action_frame, text="Cambiar Estado:").pack(side='left')
status_var = StringVar()
status_combobox = ttk.Combobox(action_frame, textvariable=status_var, values=status_list)
status_combobox.pack(side='left')

change_status_button = Button(action_frame, text="Cambiar", command=change_status)
change_status_button.pack(side='left')

# Función para manejar el cierre de la ventana
def on_closing():
    global auto_update_enabled
    auto_update_enabled = False
    db.close()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

# Iniciar actualización automática
schedule_auto_update()

# Iniciar el bucle principal
root.mainloop()