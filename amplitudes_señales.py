#%%
import os
import numpy as np
import pandas as pd
from glob import glob
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
from uncertainties import ufloat, unumpy
from scipy.fft import fft, fftfreq, rfft, rfftfreq 
#%%
# Definir modelo sinusoidal
def sinusoidal(t, A, f, phi, C):
    return A * np.sin(2 * np.pi * f * t + phi) + C
#%% Importo los archivos N5
files_300_150 = glob('**/N5/**/300kHz_150dA*.txt',recursive=True)
files_300_150.sort()
files_300_125 = glob('**/N5/**/300kHz_125dA*.txt',recursive=True)
files_300_125.sort()
files_300_100 = glob('**/N5/**/300kHz_100dA*.txt',recursive=True)
files_300_100.sort()

files_135_150 = glob('**/N5/**/135kHz_150dA*.txt',recursive=True)
files_135_150.sort()
files_135_125 = glob('**/N5/**/135kHz_125dA*.txt',recursive=True)
files_135_125.sort()
files_135_100 = glob('**/N5/**/135kHz_100dA*.txt',recursive=True)
files_135_100.sort()

#%% 300 150 N5
amplitud_300_150=[]
for archivo in files_300_150[1:-3]:
    print(archivo)
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),300e3,0,np.mean(ch1)])
    print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    print(f'Frecuencia: {popt[1]:.2f} Hz')
    print(f'Fase: {popt[2]:.2f} rad')
    print(f'Offset: {popt[3]*1e3:.2f} mV')
    amplitud_300_150.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    plt.plot(t,sinusoidal(t,*popt),lw=2)
    plt.xlim(0,5/popt[1])
    plt.ylim(-2*popt[0],2*popt[0])
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    subdirectorio='N5/graficos_300_150'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)    
    plt.show()
print(f'Amplitud 300 kHz 150 dA: {ufloat(np.mean(amplitud_300_150),np.std(amplitud_300_150)):.2f} mV\n','-'*60)

#%% 300 125
amplitud_300_125=[]
for archivo in files_300_125[1:-4]:    
    print(archivo)    
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),300e3,0,np.mean(ch1)])
    print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    print(f'Frecuencia: {popt[1]:.2f} Hz')
    print(f'Fase: {popt[2]:.2f} rad')
    print(f'Offset: {popt[3]*1e3:.2f} mV')
    amplitud_300_125.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    plt.plot(t,sinusoidal(t,*popt),lw=2)
    plt.xlim(0,5/popt[1])
    plt.ylim(-2*popt[0],2*popt[0])
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    subdirectorio='N5/graficos_300_125'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)
    plt.show()
print(f'Amplitud 300 kHz 125 dA: {ufloat(np.mean(amplitud_300_125),np.std(amplitud_300_125)):.2f} mV\n','-'*60)

#%% 300 100 
amplitud_300_100=[]
for archivo in files_300_100[1:-4]:    
    print(archivo)    
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),300e3,0,np.mean(ch1)])
    print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    print(f'Frecuencia: {popt[1]:.2f} Hz')
    print(f'Fase: {popt[2]:.2f} rad')
    print(f'Offset: {popt[3]*1e3:.2f} mV')
    amplitud_300_100.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    plt.plot(t,sinusoidal(t,*popt),lw=2)
    plt.xlim(0,5/popt[1])
    plt.ylim(-2*popt[0],2*popt[0])
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    subdirectorio='N5/graficos_300_100'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)
    plt.show()
print(f'Amplitud 300 kHz 100 dA: {ufloat(np.mean(amplitud_300_100),np.std(amplitud_300_100)):.2f} mV\n','-'*60)  
#%% 135 150
amplitud_135_150=[]
for archivo in files_135_150[1:-3]:
    print(archivo)
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),135e3,0,np.mean(ch1)])
    print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    print(f'Frecuencia: {popt[1]:.2f} Hz')
    print(f'Fase: {popt[2]:.2f} rad')
    print(f'Offset: {popt[3]*1e3:.2f} mV')
    amplitud_135_150.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    plt.plot(t,sinusoidal(t,*popt),lw=2)
    plt.xlim(0,5/popt[1])
    plt.ylim(-2*popt[0],2*popt[0])
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    subdirectorio='N5/graficos_135_150'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)
    plt.show()
print(f'Amplitud 135 kHz 150 dA: {ufloat(np.mean(amplitud_135_150),np.std(amplitud_135_150)):.2f} mV\n','-'*60)
#%% 135 125
amplitud_135_125=[]
for archivo in files_135_125[1:-4]:    
    print(archivo)    
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),135e3,0,np.mean(ch1)])
    print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    print(f'Frecuencia: {popt[1]:.2f} Hz')
    print(f'Fase: {popt[2]:.2f} rad')
    print(f'Offset: {popt[3]*1e3:.2f} mV')
    amplitud_135_125.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    plt.plot(t,sinusoidal(t,*popt),lw=2)
    plt.xlim(0,5/popt[1])
    plt.ylim(-2*popt[0],2*popt[0])
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    subdirectorio='N5/graficos_135_125'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)
    plt.show()
print(f'Amplitud 135 kHz 125 dA: {ufloat(np.mean(amplitud_135_125),np.std(amplitud_135_125)):.2f} mV\n','-'*60)
#%% 135 100
amplitud_135_100=[]
for archivo in files_135_100[1:-4]:    
    print(archivo)    
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),135e3,0,np.mean(ch1)])
    print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    print(f'Frecuencia: {popt[1]:.2f} Hz')
    print(f'Fase: {popt[2]:.2f} rad')
    print(f'Offset: {popt[3]*1e3:.2f} mV')
    amplitud_135_100.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    plt.plot(t,sinusoidal(t,*popt),lw=2)
    plt.xlim(0,5/popt[1])
    plt.ylim(-2*popt[0],2*popt[0])
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    subdirectorio='N5/graficos_135_100'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)
    plt.show()    
print(f'Amplitud 135 kHz 100 dA: {ufloat(np.mean(amplitud_135_100),np.std(amplitud_135_100)):.2f} mV\n','-'*60)    

#%% 
# Repito para N1
files_N1_300_150 = glob('**/N1/**/300kHz_150dA*.txt',recursive=True)
files_N1_300_150.sort()
files_N1_300_125 = glob('**/N1/**/300kHz_125dA*.txt',recursive=True)
files_N1_300_125.sort()
files_N1_300_100 = glob('**/N1/**/300kHz_100dA*.txt',recursive=True)
files_N1_300_100.sort()

files_N1_135_150 = glob('**/N1/**/135kHz_150dA*.txt',recursive=True)
files_N1_135_150.sort()
files_N1_135_125 = glob('**/N1/**/135kHz_125dA*.txt',recursive=True)
files_N1_135_125.sort()
files_N1_135_100 = glob('**/N1/**/135kHz_100dA*.txt',recursive=True)
files_N1_135_100.sort()

#%%#%% 300 150 N1
from funciones_procesado import recorte ,fourier_señales_5,ajusta_seno , resta_inter

path_fondo='N1/250826_135856_300_150_N1/300kHz_150dA_100Mss_bobN1Pm0000.txt'
path_file='N1/250826_135856_300_150_N1/300kHz_150dA_100Mss_bobN1Pm0004.txt'


data_fondo=np.loadtxt(path_fondo, comments="#", delimiter="\t", skiprows=2)    
t_fondo=data_fondo[:,0]
ch1_fondo=data_fondo[:,1]
ch2_fondo=data_fondo[:,2]

data_file=np.loadtxt(path_file, comments="#", delimiter="\t", skiprows=2)    
t=data_file[:,0]
ch1=data_file[:,1]
ch2=data_file[:,2]


offset_m , amp_m, frec_m , fase_m = ajusta_seno(t,ch2)
offset_f , amp_f, frec_f , fase_f = ajusta_seno(t_fondo,ch2_fondo)


Resta_m , t_m , v_r_m, figura_m = resta_inter(t,ch1,ch2,fase_m,frec_m,offset_m,t_fondo,ch1_fondo,ch2_fondo,fase_f,frec_f,'muestra')
t_m_3, v_r_m_3 , Resta_m_3, N_ciclos_m, figura_m_3 = recorte(t_m,v_r_m,Resta_m,frec_m,'muestra')
_, _, muestra_rec_impar,_,f_0,_,_, _,_ = fourier_señales_5(t_m_3,Resta_m_3,v_r_m_3,delta_t=1e-8,polaridad=1,filtro=0.05,frec_limite=350e3,name='test')

popt,pcov=curve_fit(sinusoidal, t_m_3, muestra_rec_impar, p0=[0.005,f_0,0,np.mean(muestra_rec_impar)])
print(f'Amplitud: {popt[0]*1e3:.2f} mV')
print(f'Frecuencia: {popt[1]:.2f} Hz')
print(f'Fase: {popt[2]:.2f} rad')
print(f'Offset: {popt[3]*1e3:.2f} mV')

#%%
fig, ax = plt.subplots(figsize=(8,4),constrained_layout=True)

plt.plot(t_m_3,muestra_rec_impar,'.-',alpha=0.8)



#%%
amplitud_N1_300_150=[]
for archivo in files_N1_300_150[:4]:
    print(archivo)
    data=np.loadtxt(archivo, comments="#", delimiter="\t", skiprows=2)    
    t=data[:,0]
    ch1=data[:,1]
    # popt,pcov=curve_fit(sinusoidal, t, ch1, p0=[np.std(ch1),300e3,0,np.mean(ch1)])
    # print(f'Amplitud: {popt[0]*1e3:.2f} mV')
    # print(f'Frecuencia: {popt[1]:.2f} Hz')
    # print(f'Fase: {popt[2]:.2f} rad')
    # print(f'Offset: {popt[3]*1e3:.2f} mV')
    # amplitud_N1_300_150.append(abs(popt[0])*1e3)
    
    fig,ax = plt.subplots(figsize=(8,4),constrained_layout=True)
    plt.plot(t,ch1,'.-',alpha=0.8)
    #plt.plot(t,sinusoidal(t,*popt),lw=2)
    # plt.xlim(0,5/popt[1])
    # plt.ylim(-3*popt[0]+popt[3],3*popt[0]+popt[3])
    # plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}\nAmplitud={popt[0]*1e3:.2f} mV")
    plt.title(f"Ajuste {os.path.split(archivo)[-1][:-4]}")
    plt.grid()
    plt.xlabel("Tiempo [s]")
    plt.ylabel("Voltaje [mV]")
    # subdirectorio='N1/graficos_300_150'
    # if not os.path.exists(subdirectorio):
    #     os.makedirs(subdirectorio)
    # plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)    
    # plt.show()
# print(f'Amplitud N1 300 kHz 150 dA: {ufloat(np.mean(amplitud_300_150),np.std(amplitud_300_150)):.2f} mV\n','-'*60)



#%%
plt.plot(t,ch1)
plt.plot(t_m_3,muestra_rec_impar)

plt.xlim(0,2.5e-5)
plt.ylim(-0.05,0.05)
# %%
import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import rfft, rfftfreq, irfft  # irfft para reconstrucción real
t = t
voltaje = ch1
# ---- Datos de ejemplo ----
# t = np.linspace(0, 1, 1000, endpoint=False)
# voltaje = np.sin(2*np.pi*50*t) + 0.5*np.sin(2*np.pi*120*t) + np.random.normal(0,0.3, len(t))

# Asegúrate de que t está uniformemente espaciado
dt = t[1] - t[0]        # paso temporal
N = len(t)              # número de muestras
fs = 1 / dt             # frecuencia de muestreo

# ---- FFT ----
yf = rfft(voltaje)               # Transformada de Fourier de la señal
xf = rfftfreq(N, dt)             # Frecuencias asociadas

# ---- Filtrado ----
# ejemplo: eliminar frecuencias mayores a 60 Hz
cutoff = 310e3
filtro = np.abs(xf) < cutoff
yf_filtrado = yf * filtro

# ---- Reconstrucción ----
voltaje_filtrado = irfft(yf_filtrado, n=N)

# ---- Gráficas ----
plt.figure(figsize=(12,6))

plt.subplot(2,1,1)
plt.plot(t, voltaje, label="Señal original")
plt.legend()
plt.xlabel("Tiempo [s]")
plt.ylabel("Voltaje")

plt.subplot(2,1,2)
plt.plot(xf, np.abs(yf), label="FFT original")
plt.plot(xf, np.abs(yf_filtrado), label="FFT filtrada", alpha=0.7)
plt.legend()
plt.xlabel("Frecuencia [Hz]")
plt.ylabel("Magnitud")

# --- Superponer original y filtrada ---
plt.figure(figsize=(10,4))
plt.plot(t, voltaje, label="Señal original", alpha=0.7)
plt.plot(t, voltaje_filtrado, label="Señal filtrada", color="orange", linewidth=2)
plt.legend()
plt.xlabel("Tiempo [s]")
plt.ylabel("Voltaje")
plt.title("Señal original vs señal filtrada")
plt.tight_layout()
plt.show()