import numpy as np
import time
import os
import sys

WIDTH, HEIGHT = 40, 80
R1 = 10
R2 = 20
CHARS = ".,-~:;=!*#$@"


def render_frame(A, B):
    output = np.full((HEIGHT, WIDTH), ' ')
    zbuffer = np.zeros((HEIGHT, WIDTH))

    for theta in np.arange(0, 2 * np.pi, 0.07):
        for phi in np.arange(0, 2 * np.pi, 0.02):
            cosA, sinA = np.cos(A), np.sin(A)
            cosB, sinB = np.cos(B), np.sin(B)
            ct, st = np.cos(theta), np.sin(theta)
            cp, sp = np.cos(phi), np.sin(phi)

            circlex = R2 + R1 * ct
            circley = R1 * st

            z = sinB * circley + cosB * circlex * sp
            x = cosB * circlex * cp + sinB * z
            y = cosA * circley - sinA * circlex * sp

            mess = 1 / (z * sinA + cosA * circlex * sp + 30)

            xp = int(WIDTH / 2 + 40 * mess * x)
            yp = int(HEIGHT / 2 - 20 * mess * y)

            if 0 <= xp < WIDTH and 0 <= yp < HEIGHT:
                L = cosB * cp * st - sinB * ct - sinA * sp * st + cosA * (cosB * st + sinB * cp)
                if mess > zbuffer[yp, xp]:
                    zbuffer[yp, xp] = mess
                    luminance_index = int(L * 8)
                    if luminance_index > 0:
                        output[yp, xp] = CHARS[luminance_index if luminance_index < len(CHARS) else -1]
                    else:
                        output[yp, xp] = '.'

    print('\x1b[H')
    for row in output:
        print(''.join(row))


def gener():
    A = 0.0
    B = 0.0

    os.system('cls' if os.name == 'nt' else 'clear')

    try:
        iter = 200
        while True:
            iter = iter - 1
            if iter <= 0:
                break
            render_frame(A, B)
            A += 0.04
            B += 0.02
            time.sleep(0.01)

    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":

    gener()