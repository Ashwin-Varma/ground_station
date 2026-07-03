import tkinter as tk
from tkinter import ttk
import time
import subprocess
import os
import sys
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import NullFormatter,NullLocator
import numpy as np
python_executable = sys.executable

processes=[]

if len(sys.argv) > 2:
    PAYLOAD_CSV = sys.argv[1]
    FCC_CSV = sys.argv[2]
    mainfile=sys.argv[3]
else:
    print("❌ No filenames received.")
    PAYLOAD_CSV = 'payload_log.csv'
    FCC_CSV = 'fcc_log.csv'
    mainfile="N\A"

root = tk.Tk()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.title("Ground_Station")
root.configure(bg='#000000')
root.geometry(f"{screen_width}x{screen_height}")


def on_closing():
    print("🛑 Window is closing... stopping all processes")
    for p in processes:
        if p.poll() is None:  # If still running
            try:
                p.terminate()  # Gracefully ask to quit
                p.wait(timeout=5)
            except Exception:
                p.kill()  # Force kill if not responding
    root.destroy()



def check_status_files():
    try:
        with open("fcc_status.txt") as f:
            fcc_status = f.read().strip()
    except FileNotFoundError:
        fcc_status = "unknown"

    try:
        with open("payload_status.txt") as f:
            payload_status = f.read().strip()
    except FileNotFoundError:
        payload_status = "unknown"

    # if fcc_status=="CONNECTED":
    #     FCCval_title.config(text=f"{fcc_status}",fg="#43A047")
    # elif fcc_status=="NOT CONNECTED":
    #     FCCval_title.config(text=f"{fcc_status}",fg="#FF5555")
    # else:
    #     FCCval_title.config(text=f"{fcc_status}", fg="#B0BEC5")
    FCCval_title.config(text="CONNECTED", fg="#43A047")

    if payload_status=="CONNECTED":
        payloadval_title.config(text=f"{payload_status}",fg="#43A047")
    elif payload_status=="NOT CONNECTED":
        payloadval_title.config(text=f"{payload_status}",fg="#FF5555")
    else:
        payloadval_title.config(text=f"{payload_status}", fg="#B0BEC5")

    root.after(100)

def start(PAYLOAD_CSV,FCC_CSV):
    global processes

    #p1=subprocess.Popen([python_executable, 'flight_monitor.py', PAYLOAD_CSV, FCC_CSV])
    p1=subprocess.Popen([python_executable, 'f2.py'])
    p2=subprocess.Popen([python_executable, 'LoraLogger.py', PAYLOAD_CSV, FCC_CSV])
    time.sleep(0.2)
    file_path = PAYLOAD_CSV
    file_path2= "fcc_data.csv"
    FCCval_title.config(text="CONNECTED", fg="#43A047")
    # payloadval_title.config(text="CONNECTED", fg="#43A047")

    #processes=[p1,p2]
    check_status_files()

    fig1, ax1 = plt.subplots(figsize=(10, 5))
    canvas1 = FigureCanvasTkAgg(fig1, master=root)
    canvas1_widget = canvas1.get_tk_widget()
    canvas1_widget.place(x=25,y=105,height=180,width=285)  # altitude

    fig2, ax2 = plt.subplots(figsize=(10, 5))
    canvas2 = FigureCanvasTkAgg(fig2, master=root)
    canvas2_widget = canvas2.get_tk_widget()
    canvas2_widget.place(x=340,y=105, height=180, width=285)

    fig3, ax3 = plt.subplots(figsize=(10, 5))
    canvas3 = FigureCanvasTkAgg(fig3, master=root)
    canvas3_widget = canvas3.get_tk_widget()
    canvas3_widget.place(x=25,y=495, height=180, width=285)

    fig4, ax4 = plt.subplots(figsize=(10, 5))
    canvas4 = FigureCanvasTkAgg(fig4, master=root)
    canvas4_widget = canvas4.get_tk_widget()
    canvas4_widget.place(x = 25, y = 300, height = 180, width = 285)

    fig5, ax5 = plt.subplots(figsize=(10, 5))
    canvas5 = FigureCanvasTkAgg(fig5, master=root)
    canvas5_widget = canvas5.get_tk_widget()
    canvas5_widget.place(x=655,y=105, height=180, width=285)

    fig6, ax6 = plt.subplots(figsize=(10, 5))
    canvas6 = FigureCanvasTkAgg(fig6, master=root)
    canvas6_widget = canvas6.get_tk_widget()
    canvas6_widget.place(x=970,y=105, height=180, width=285)
    
    def update_plot():
        try:

            df = pd.read_csv(file_path)
            df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
            df = df.dropna(subset=['timestamp'])
            df = df.tail(20)

            df2 = pd.read_csv(file_path2)
            df2['timestamp'] = pd.to_datetime(df2['timestamp'], errors='coerce')
            df2 = df2.dropna(subset=['timestamp'])
            df2 = df2.tail(20)

            ax1.clear()

            # Set background colors
            fig1.patch.set_facecolor('black')
            ax1.set_facecolor('black')

            # Plot in elegant cyan with dots
            ax1.plot(df2['timestamp'], df2['altitude'], marker='', linestyle='-', color='#00FFFF', linewidth=0.5)

            # Title
            ax1.set_title('FCC altitude VS TIME', fontsize=8, color='white', fontweight='bold', pad=2)

            # Hide X-axis label and ticks completely
            ax1.set_xlabel('')
            ax1.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)

            # Y-axis label
            ax1.set_ylabel('altitude', fontsize=8, color='#F0F0F0', labelpad=4)

            # Hide X-axis formatter and locator (fully clean)
            ax1.xaxis.set_major_formatter(NullFormatter())
            ax1.xaxis.set_major_locator(NullLocator())

            # Y-axis ticks
            plt.setp(ax1.yaxis.get_majorticklabels(), fontsize=7, color='#FFFFFF', fontweight='semibold')


            # Spines in yellow
            for spine in ax1.spines.values():
                spine.set_visible(False)
            ax1.spines['left'].set_visible(True)
            ax1.spines['bottom'].set_visible(True)
            ax1.spines['left'].set_color('#FFD700')
            ax1.spines['bottom'].set_color('#FFD700')
            ax1.grid(True, linestyle='--', linewidth=0.4, color='#333333')
            ax1.margins(x=0.02, y=0.15)
            fig1.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.1)

            ax2.clear()

            # Set background colors
            fig2.patch.set_facecolor('black')
            ax2.set_facecolor('black')

            # Plot Gyroscope data
            ax2.plot(df2['timestamp'], df2['acc_x'], label='ACC X', color='cyan', linewidth=0.5, marker='')
            ax2.plot(df2['timestamp'], df2['acc_y'], label='ACC Y', color='magenta', linewidth=0.5, marker='')
            ax2.plot(df2['timestamp'], df2['acc_z'], label='Acc Z', color='yellow', linewidth=0.5, marker='')

            # Title
            ax2.set_title('FCC Acceleration VS TIME', fontsize=8, color='white', fontweight='bold', pad=2)

            # Hide X-axis label and ticks completely
            ax2.set_xlabel('')
            ax2.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)
            ax2.xaxis.set_major_formatter(NullFormatter())
            ax2.xaxis.set_major_locator(NullLocator())

            # Y-axis label
            ax2.set_ylabel('Gyroscope', fontsize=8, color='#F0F0F0', labelpad=4)

            # Y-axis ticks
            plt.setp(ax2.yaxis.get_majorticklabels(), fontsize=7, color='#FFFFFF', fontweight='semibold')

            # Spines (yellow, clean look)
            for spine in ax2.spines.values():
                spine.set_visible(False)
            ax2.spines['left'].set_visible(True)
            ax2.spines['bottom'].set_visible(True)
            ax2.spines['left'].set_color('#FFD700')
            ax2.spines['bottom'].set_color('#FFD700')


            ax2.grid(True, linestyle='--', linewidth=0.4, color='#333333')

            ax2.margins(x=0.02, y=0.15)
            fig2.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.1)

            legend = ax2.legend(loc='lower right', facecolor='black', framealpha=0, edgecolor='white', fontsize=7)
            for text in legend.get_texts():
                text.set_color('white')  # or use '#F0F0F0' for a soft white


            ax3.clear()

            # Set background colors
            fig3.patch.set_facecolor('black')
            ax3.set_facecolor('black')

            # Plot in elegant cyan with dots
            ax3.plot(df['timestamp'], df['acc_z'], marker='', linestyle='-', color='#00FFFF', linewidth=0.5)

            # Title
            ax3.set_title('PAYLOAD ACCN VS TIME', fontsize=8, color='white', fontweight='bold', pad=4)

            # Hide X-axis label and ticks completely
            ax3.set_xlabel('')
            ax3.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)

            # Y-axis label
            ax3.set_ylabel('Acceleration', fontsize=8, color='#F0F0F0', labelpad=4)

            # Hide X-axis formatter and locator (fully clean)
            ax3.xaxis.set_major_formatter(NullFormatter())
            ax3.xaxis.set_major_locator(NullLocator())

            # Y-axis ticks
            plt.setp(ax3.yaxis.get_majorticklabels(), fontsize=7, color='#FFFFFF', fontweight='semibold')

            # Spines in yellow
            for spine in ax3.spines.values():
                spine.set_visible(False)
            ax3.spines['left'].set_visible(True)
            ax3.spines['bottom'].set_visible(True)
            ax3.spines['left'].set_color('#FFD700')
            ax3.spines['bottom'].set_color('#FFD700')

            # Grid
            ax3.grid(True, linestyle='--', linewidth=0.4, color='#333333')

            # Margins and spacing
            ax3.margins(x=0.02, y=0.15)
            fig3.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.1)

            ax4.clear()

            # Set background colors
            fig4.patch.set_facecolor('black')
            ax4.set_facecolor('black')

            # Plot in elegant cyan with dots
            ax4.plot(df['timestamp'], df['bmp_alt'], marker='', linestyle='-', color='#00FFFF', linewidth=0.5)

            # Title
            ax4.set_title('PAYLOAD altitude VS TIME', fontsize=8, color='white', fontweight='bold', pad=2)

            # Hide X-axis label and ticks completely
            ax4.set_xlabel('')
            ax4.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)

            # Y-axis label
            ax4.set_ylabel('altitude', fontsize=8, color='#F0F0F0', labelpad=4)

            # Hide X-axis formatter and locator (fully clean)
            ax4.xaxis.set_major_formatter(NullFormatter())
            ax4.xaxis.set_major_locator(NullLocator())

            # Y-axis ticks
            plt.setp(ax4.yaxis.get_majorticklabels(), fontsize=7, color='#FFFFFF', fontweight='semibold')

            # Spines in yellow
            for spine in ax4.spines.values():
                spine.set_visible(False)
            ax4.spines['left'].set_visible(True)
            ax4.spines['bottom'].set_visible(True)
            ax4.spines['left'].set_color('#FFD700')
            ax4.spines['bottom'].set_color('#FFD700')

            # Grid
            ax4.grid(True, linestyle='--', linewidth=0.4, color='#333333')

            # Margins and spacing
            ax4.margins(x=0.02, y=0.15)
            fig4.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.1)

            ax5.clear()

            # Set background colors
            fig5.patch.set_facecolor('black')
            ax5.set_facecolor('black')

            # Plot in elegant cyan with dots
            ax5.plot(df2['timestamp'], df2['roll'],label='Roll', marker='', linestyle='-', color='#00FFFF', linewidth=0.5)
            ax5.plot(df2['timestamp'], df2['pitch'],label='Pitch', marker='', linestyle='-', color='#00FFFF', linewidth=0.5)
            ax5.plot(df2['timestamp'], df2['yaw'],label='Yaw', marker='', linestyle='-', color='#00FFFF', linewidth=0.5)

            # Title
            ax5.set_title('FCC Gyro VS TIME', fontsize=10, color='white', fontweight='bold', pad=4)

            # Hide X-axis label and ticks completely
            ax5.set_xlabel('')
            ax5.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)

            # Y-axis label
            ax5.set_ylabel('ACCELERATION', fontsize=8, color='#F0F0F0', labelpad=4)

            # Hide X-axis formatter and locator (fully clean)
            ax5.xaxis.set_major_formatter(NullFormatter())
            ax5.xaxis.set_major_locator(NullLocator())

            # Y-axis ticks
            plt.setp(ax5.yaxis.get_majorticklabels(), fontsize=7, color='#FFFFFF', fontweight='semibold')

            # Spines in yellow
            for spine in ax5.spines.values():
                spine.set_visible(False)
            ax5.spines['left'].set_visible(True)
            ax5.spines['bottom'].set_visible(True)
            ax5.spines['left'].set_color('#FFD700')
            ax5.spines['bottom'].set_color('#FFD700')

            # Grid
            ax5.grid(True, linestyle='--', linewidth=0.4, color='#333333')

            # Margins and spacing
            ax5.margins(x=0.02, y=0.15)
            fig5.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.1)

            ax6.clear()

            # Set background colors
            fig6.patch.set_facecolor('black')
            ax6.set_facecolor('black')

            # Plot in elegant cyan with dots
            ax6.plot(df2['timestamp'], df2['gnss_sats'], marker='', linestyle='-', color='#00FFFF', linewidth=0.5)

            # Title
            ax6.set_title('FCC Satellite VS TIME', fontsize=8, color='white', fontweight='bold', pad=2)

            # Hide X-axis label and ticks completely
            ax6.set_xlabel('')
            ax6.tick_params(axis='x', which='both', bottom=False, top=False, labelbottom=False)

            # Y-axis label
            ax6.set_ylabel('Speed', fontsize=8, color='#F0F0F0', labelpad=4)

            # Hide X-axis formatter and locator (fully clean)
            ax6.xaxis.set_major_formatter(NullFormatter())
            ax6.xaxis.set_major_locator(NullLocator())

            # Y-axis ticks
            plt.setp(ax6.yaxis.get_majorticklabels(), fontsize=7, color='#FFFFFF', fontweight='semibold')

            # Spines in yellow
            for spine in ax6.spines.values():
                spine.set_visible(False)
            ax6.spines['left'].set_visible(True)
            ax6.spines['bottom'].set_visible(True)
            ax6.spines['left'].set_color('#FFD700')
            ax6.spines['bottom'].set_color('#FFD700')

            # Grid
            ax6.grid(True, linestyle='--', linewidth=0.4, color='#333333')

            # Margins and spacing
            ax6.margins(x=0.02, y=0.15)
            fig6.subplots_adjust(left=0.14, right=0.97, top=0.88, bottom=0.1)

            canvas1.draw()
            canvas2.draw()
            canvas3.draw()
            canvas4.draw()
            canvas5.draw()
            canvas6.draw()

        except Exception as e:
            print(f"Error updating plot: {e}")

        if root.winfo_exists():
            root.after(1000, update_plot)

    update_plot()
    fcc = {}
    payload = {}

    def update_latest_values():
        global fcc, payload
        try:
            df_latest = pd.read_csv(file_path)
            #df_latest['timestamp'] = pd.to_datetime(df_latest['timestamp'], errors='coerce')
            #df_latest = df_latest.dropna(subset=['timestamp'])

            if not df_latest.empty:
                last_row_payload = df_latest.iloc[-1]
                payload = last_row_payload.to_dict()
            else:
                payload=0

            df2_latest = pd.read_csv(file_path2)
            #df2_latest['timestamp'] = pd.to_datetime(df2_latest['timestamp'], errors='coerce')
            #df2_latest = df2_latest.dropna(subset=['timestamp'])

            if not df2_latest.empty:
                last_row_fcc = df2_latest.iloc[-1]
                fcc = last_row_fcc.to_dict()
            else:
                fcc=0

            def safe_float(val):
                try:
                    return float(val)
                except:
                    return None
            if(fcc):
                statusval_title.config(text=f"{fcc.get('status_byte')}")
                labels["team_id"].config(
                    text=f"Team Id: {(fcc.get('team_id')):.3f}" if fcc.get(
                        'team_id') not in [
                                                                                             None,
                                                                                             ''] else "Team Id: ---")
                labels["timestamp"].config(
                    text=f"Timestamp: {safe_float(fcc.get('timestamp')):.3f}" if fcc.get('timestamp') not in [None,
                                                                                                           ''] else "Timestamp: ---")
                
                labels["packet_number"].config(
                    text=f"Packet number: {safe_float(fcc.get('packet_number')):.3f}" if fcc.get('packet_number') not in [None,
                                                                                                           ''] else "Packet number: ---")
                
                labels["altitude"].config(
                    text=f"Altitude: {safe_float(fcc.get('altitude')):.3f}" if fcc.get('altitude') not in [None,
                                                                                               ''] else "Altitude: ---")
                
                labels["pressure"].config(
                    text=f"PRESSURE: {safe_float(fcc.get('pressure')):.3f}" if fcc.get('pressure') not in [None,
                                                                                                           ''] else "PRESSURE: ---")
                
                labels["temperature"].config(
                    text=f"TEMPERATURE: {safe_float(fcc.get('temperature')):.3f}" if fcc.get('temperature') not in [
                        None,
                        ''] else "TEMPERATURE: ---")
                
                labels["voltage"].config(
                    text=f"Voltage: {safe_float(fcc.get('voltage')):.3f}" if fcc.get('voltage') not in [
                        None,
                        ''] else "Voltage ---")
                
                labels["gnss_time"].config(
                    text=f"GNSS time: {safe_float(fcc.get('gnss_time')):.3f}" if fcc.get('gnss_time') not in [None,
                                                                                                              ''] else "GNSS time: ---")
                
                labels["gnss_lat"].config(
                    text=f"GNSS latitude: {safe_float(fcc.get('gnss_lat')):.3f}" if fcc.get('gnss_lat') not in [None,
                                                                                                              ''] else "GNSS latitude: ---")
                
                labels["gnss_long"].config(
                    text=f"GNSS longitude: {safe_float(fcc.get('gnss_long')):.3f}" if fcc.get('gnss_long') not in [None,
                                                                                                              ''] else "GNSS longitude: ---")
                
                labels["gnss_altt"].config(
                    text=f"GNSS altitude: {safe_float(fcc.get('gnss_alt')):.3f}" if fcc.get('gnss_alt') not in [None,
                                                                                                              ''] else "GNSS altitude: ---")
                
                labels["gnss_sats"].config(
                    text=f"SAT COUNT: {safe_float(fcc.get('gnss_sats')):.3f}" if fcc.get('gnss_sats') not in [None,
                                                                                                              ''] else "SAT COUNT: ---")
                
                labels["acc_x"].config(
                    text=f"ACCN_X: {safe_float(fcc.get('acc_x')):.3f}" if fcc.get('acc_x') not in [None,
                                                                                                   ''] else "ACCN_X: ---")
                
                labels["acc_y"].config(
                    text=f"ACCN_Y: {safe_float(fcc.get('acc_y')):.3f}" if fcc.get('acc_y') not in [None,
                                                                                                   ''] else "ACCN_Y: ---")
                
                labels["acc_z"].config(
                    text=f"ACCN_Z: {safe_float(fcc.get('acc_z')):.3f}" if fcc.get('acc_z') not in [None,
                                                                                                   ''] else "ACCN_Z: ---")
                
                labels["pitch"].config(
                    text=f"Pitch: {safe_float(fcc.get('pitch')):.3f}" if fcc.get('pitch') not in [None,
                                                                                                   ''] else "Pitch: ---")
                
                labels["roll"].config(
                    text=f"roll: {safe_float(fcc.get('roll')):.3f}" if fcc.get('roll') not in [None,
                                                                                                   ''] else "roll: ---")
                
                labels["yaw"].config(
                    text=f"Yaw: {safe_float(fcc.get('yaw')):.3f}" if fcc.get('yaw') not in [None,
                                                                                                   ''] else "yaw: ---")
                
                labels["state"].config(
                    text=f"Status: {safe_float(fcc.get('state')):.3f}" if fcc.get('state') not in [None,
                                                                                                   ''] else "Status: ---")
                
                
            if payload:
                labels_payload["BMP_ALT"].config(
                    text=f"BMP ALT: {safe_float(payload.get('bmp_alt')):.3f}" if safe_float(
                        payload.get('bmp_alt')) is not None else "BMP ALT: ---")

                labels_payload["GPS_ALT"].config(
                    text=f"GPS ALT: {safe_float(payload.get('gps_alt')):.3f}" if safe_float(
                        payload.get('gps_alt')) is not None else "GPS ALT: ---")

                labels_payload["LATITUDE"].config(
                    text=f"LATITUDE: {payload.get('latitude')}" if payload.get('latitude') not in [None,
                                                                                                   ''] else "LATITUDE: ---")

                labels_payload["LONGITUDE"].config(
                    text=f"LONGITUDE: {payload.get('longitude')}" if payload.get('longitude') not in [None,
                                                                                                      ''] else "LONGITUDE: ---")

                labels_payload["AQI"].config(
                    text=f"AQI: {safe_float(payload.get('aqi')):.3f}" if safe_float(
                        payload.get('aqi')) is not None else "AQI: ---")

                labels_payload["ACC_X"].config(
                    text=f"ACC_X: {safe_float(payload.get('acc_x')):.3f}" if safe_float(
                        payload.get('acc_x')) is not None else "ACC_X: ---")

                labels_payload["ACC_Y"].config(
                    text=f"ACC_Y: {safe_float(payload.get('acc_y')):.3f}" if safe_float(
                        payload.get('acc_y')) is not None else "ACC_Y: ---")

                labels_payload["ACC_Z"].config(
                    text=f"ACC_Z: {safe_float(payload.get('acc_z')):.3f}" if safe_float(
                        payload.get('acc_z')) is not None else "ACC_Z: ---")

                labels_payload["YAW"].config(
                    text=f"YAW: {safe_float(payload.get('yaw')):.3f}" if safe_float(
                        payload.get('yaw')) is not None else "YAW: ---")

                labels_payload["PITCH"].config(
                    text=f"PITCH: {safe_float(payload.get('pitch')):.3f}" if safe_float(
                        payload.get('pitch')) is not None else "PITCH: ---")

                labels_payload["ROLL"].config(
                    text=f"ROLL: {safe_float(payload.get('roll')):.3f}" if safe_float(
                        payload.get('roll')) is not None else "ROLL: ---")

                labels_payload["DRIFT"].config(
                    text=f"DRIFT: {safe_float(payload.get('drift')):.3f}" if safe_float(
                        payload.get('drift')) is not None else "DRIFT: ---")
            # For debugging: print recent values
            #print("\nFCC Latest:", fcc)
            #print("Payload Latest:", payload)

        except Exception as e:
            print(f"Error updating latest values: {e}")

        if root.winfo_exists():
            root.after(1000, update_latest_values)

    # Start the dictionary updater loop
    update_latest_values()



yellow_box = tk.Frame(
    root,
    width=295,
    height=190,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)
yellow_box2 = tk.Frame(
    root,
    width=295,
    height=190,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)
yellow_box3 = tk.Frame(
    root,
    width=295,
    height=190,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)
yellow_box4 = tk.Frame(
    root,
    width=295,
    height=190,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)

yellow_box5 = tk.Frame(
    root,
    width=295,
    height=190,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)

yellow_box6 = tk.Frame(
    root,
    width=295,
    height=190,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)


yellow_box8 = tk.Frame(
    root,
    width=295,
    height=385,
    bg="#000000",                  # Dark interior
    highlightbackground="yellow", # Yellow outline
    highlightthickness=1,         # ✅ Thin border
    bd=0                          # No extra border/bevel
)


yellow_box.place(x=20, y=100)  # Place exactly where you want
yellow_box2.place(x=20, y=295)
yellow_box3.place(x=20,y=490)
yellow_box4.place(x=335,y=100)
yellow_box5.place(x=650,y=100)
yellow_box6.place(x=965,y=100)

yellow_box8.place(x=965,y=296)

FCCtitle_frame = tk.Label(root, text="FCC INFORMATION", font=("Consolas", 14, "bold"),
                           fg="#FFD700", bg="black", bd=0, relief="groove")
FCCtitle_frame.place(x=539, y=297)
FCCtitle_frame.lift()

labels = {}
fcclabels = [
    "team_id", "timestamp", "packet_number", "altitude", "pressure",
    "temperature", "voltage", "gnss_time", "gnss_lat", "gnss_long",
    "gnss_alt", "gnss_sats", "acc_x", "acc_y", "acc_z",
    "pitch", "roll", "yaw", "state"
]


for i, fcclabels in enumerate(fcclabels):
    lbl = tk.Label(root, text=f"{fcclabels}: ---", font=("Courier New", 10, "bold"),
                   fg="#00FFD1", bg="black", anchor="w", justify="left")

    labels[fcclabels] = lbl

labels["team_id"].place(x=360, y=330)
labels["timestamp"].place(x=360, y=355)
labels["packet_number"].place(x=360, y=380)
labels["altitude"].place(x=360, y=405)
labels["pressure"].place(x=360, y=430)
labels["temperature"].place(x=360, y=455)
labels["voltage"].place(x=360, y=480)
labels["gnss_time"].place(x=360, y=505)
labels["gnss_lat"].place(x=360, y=530)
labels["gnss_long"].place(x=360, y=555)
labels["gnss_alt"].place(x=360, y=580)
labels["gnss_sats"].place(x=360, y=605)
labels["acc_x"].place(x=360, y=630)
labels["acc_y"].place(x=660, y=630)

labels["acc_z"].place(x=660, y=330)
labels["pitch"].place(x=660, y=355)
labels["roll"].place(x=660, y=380)
labels["yaw"].place(x=660, y=405)
labels["state"].place(x=660, y=430)


payloadtitle_frame = tk.Label(root, text="PAYLOAD INFORMATION", font=("Consolas", 14, "bold"),
                           fg="#FFD700", bg="black", bd=0, relief="groove")
payloadtitle_frame.place(y=300,x=1000)
payloadtitle_frame.lift()

labels_payload = {}
payloadlabels = ["packet_number", "BMP_ALT", "GPS_ALT",
            "LATITUDE", "LONGITUDE", "TEMPERATURE", "PRESSURE",
            "AQI", "ACC_X", "ACC_Y", "ACC_Z",
            "YAW", "PITCH", "ROLL", "DRIFT", "BATTERY"]

for i, payloadlabels in enumerate(payloadlabels):
    lbl = tk.Label(root, text=f"{payloadlabels}: ---", font=("Courier New", 10, "bold"),
                   fg="#00C2A8", bg="black", anchor="w", justify="left")

    labels_payload[payloadlabels] = lbl

labels_payload["BMP_ALT"].place(x=980, y=325)
labels_payload["GPS_ALT"].place(x=980, y=355)
labels_payload["LATITUDE"].place(x=980, y=385)
labels_payload["LONGITUDE"].place(x=980, y=415)
labels_payload["AQI"].place(x=980, y=445)
labels_payload["ACC_X"].place(x=980, y=475)
labels_payload["ACC_Y"].place(x=980, y=505)
labels_payload["ACC_Z"].place(x=980, y=535)
labels_payload["YAW"].place(x=980, y=565)
labels_payload["PITCH"].place(x=980, y=595)
labels_payload["ROLL"].place(x=980, y=625)
labels_payload["DRIFT"].place(x=980, y=655)









try:
    raset_logo = tk.PhotoImage(file="raset_logo.png")
    logo_label = tk.Label(root, image=raset_logo, bg="black")
    logo_label.image = raset_logo
    logo_label.place(x=0, y=0)
except:
    pass




def on_enter(event):
    event.widget.config(fg="white")
def on_leave(event):
    event.widget.config(fg="#FFD700")

file_title = tk.Label(root, text=f"FILENAME:{mainfile}", font=("Segoe UI", 10, "italic"), fg="#AAAAAA", bg="#000000")
file_title.place(x=1050,y=70)

payload_status_title = tk.Label(root, text="PAYLOAD:", font=("Helvetica Neue", 16, "bold"), fg="#F0F0F0", bg="#000000")
FCC_status_title = tk.Label(root, text="FCC:", font=("Helvetica Neue", 16, "bold"), fg="#F0F0F0", bg="#000000")
status_title = tk.Label(root, text="STATUS:", font=("Helvetica Neue", 16, "bold"), fg="#F0F0F0", bg="#000000")

payloadval_title = tk.Label(root, text="NOT CONNECTED", font=("Helvetica Neue", 16, "bold"), fg="#FF5555", bg="#000000")
FCCval_title = tk.Label(root, text="NOT CONNECTED", font=("Helvetica Neue", 16, "bold"), fg="#FF5555", bg="#000000")
statusval_title = tk.Label(root, text="1", font=("Helvetica Neue", 16, "bold"), fg="#FFD700", bg="#000000")

payload_status_title.place(x=150,y=30)
FCC_status_title.place(x=500,y=30)
status_title.place(x=800,y=30)

payloadval_title.place(x=270,y=30)
FCCval_title.place(x=570,y=30)
statusval_title.place(x=900,y=30)



button_style = {
    "bg": "#1e1e1e",          # Elegant dark background
    "fg": "#FFD700",          # Classy yellow/gold text
    "font": ("Segoe UI", 11, "bold"),
    "activebackground": "#333333",  # On hover
    "activeforeground": "#FFFACD",  # Soft yellow on click
    "bd": 0,
    "relief": "flat",
    "cursor": "hand2",
    "width": 10
}

start_button = tk.Button(root, text="START",
                         command=lambda: start(PAYLOAD_CSV,FCC_CSV),**button_style)
start_button.place(x=1050, y=10, width=90, height=50)

#stop_button = tk.Button(root, text="STOP",command=lambda: on_closing2(),**button_style)
#stop_button.place(x=1150, y=10, width=90, height=50)

start_button.bind("<Enter>", on_enter)
start_button.bind("<Leave>", on_leave)
#stop_button.bind("<Enter>", on_enter)
#stop_button.bind("<Leave>", on_leave)

root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()
