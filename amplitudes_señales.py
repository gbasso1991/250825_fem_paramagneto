#%%
import os
import numpy as np
import pandas as pd
from glob import glob
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
from uncertainties import ufloat, unumpy
#%%
# Definir modelo sinusoidal
def sinusoidal(t, A, f, phi, C):
    return A * np.sin(2 * np.pi * f * t + phi) + C
#%%
files_300_150 = glob('**/300kHz_150dA*',recursive=True)
files_300_150.sort()
files_300_125 = glob('**/300kHz_125dA*',recursive=True)
files_300_125.sort()
files_300_100 = glob('**/300kHz_100dA*',recursive=True)
files_300_100.sort()

files_135_150 = glob('**/135kHz_150dA*',recursive=True)
files_135_150.sort()
files_135_125 = glob('**/135kHz_125dA*',recursive=True)
files_135_125.sort()
files_135_100 = glob('**/135kHz_100dA*',recursive=True)
files_135_100.sort()

#%% 300 150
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
    subdirectorio='graficos_300_150'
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
    subdirectorio='graficos_300_125'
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
    subdirectorio='graficos_300_100'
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
    subdirectorio='graficos_135_150'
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
    subdirectorio='graficos_135_125'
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
    subdirectorio='graficos_135_100'
    if not os.path.exists(subdirectorio):
        os.makedirs(subdirectorio)
    plt.savefig(os.path.join(subdirectorio,os.path.split(archivo)[-1][:-4]+'.png'),dpi=300)
    plt.show()    
print(f'Amplitud 135 kHz 100 dA: {ufloat(np.mean(amplitud_135_100),np.std(amplitud_135_100)):.2f} mV\n','-'*60)    

# %%
