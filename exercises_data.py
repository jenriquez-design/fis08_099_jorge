# -*- coding: utf-8 -*-
"""
Banco de 20 ejercicios progresivos de Análisis Dimensional para una semana completa de clases.
Organizados en 4 sesiones: Básico, Intermedio, Avanzado (Admisión) y Rayleigh/Retos.
"""

SESSIONS = [
    {"id": "all", "label": "📚 Todos (20)"},
    {"id": "s1", "label": "Sesión 1 · Básico (1–5)"},
    {"id": "s2", "label": "Sesión 2 · Homogeneidad (6–10)"},
    {"id": "s3", "label": "Sesión 3 · Admisión (11–15)"},
    {"id": "s4", "label": "Sesión 4 · Rayleigh y Retos (16–20)"}
]

EXERCISES = [
    # ================= SESIÓN 1: BÁSICO =================
    {
        "num": 1, "session": "s1", "level": "Básico", "topic": "Magnitudes derivadas",
        "statement": r"La cantidad de movimiento lineal es \(p = m v\) y el impulso mecánico es \(I = F \cdot t\). Determina las ecuaciones dimensionales de \(p\) e \(I\) y comprueba si son iguales.",
        "hint": r"Recuerda que \([m] = M\), \([v] = LT^{-1}\), \([F] = MLT^{-2}\) y \([t] = T\).",
        "steps": [
            r"Para la cantidad de movimiento: \([p] = [m][v] = M(LT^{-1}) = MLT^{-1}\).",
            r"Para el impulso: \([I] = [F][t] = (MLT^{-2})(T) = MLT^{-2+1} = MLT^{-1}\).",
            r"Conclusión: \(\boxed{[p] = [I] = MLT^{-1}}\). Ambos comparten las mismas dimensiones (en el SI: \(\text{kg}\cdot\text{m/s} = \text{N}\cdot\text{s}\))."
        ]
    },
    {
        "num": 2, "session": "s1", "level": "Básico", "topic": "Funciones trigonométricas",
        "statement": r"El torque o momento de una fuerza respecto a un eje se calcula mediante \(\tau = F \cdot d \sin\theta\), donde \(F\) es fuerza, \(d\) es distancia y \(\theta\) el ángulo. Halla \([\tau]\).",
        "hint": r"Toda función trigonométrica como \(\sin\theta\) es adimensional: \([\sin\theta] = 1\).",
        "steps": [
            r"Aplicamos corchetes a la expresión: \([\tau] = [F][d][\sin\theta]\).",
            r"Sustituimos \([F] = MLT^{-2}\), \([d] = L\) y \([\sin\theta] = 1\).",
            r"Resultado: \(\boxed{[\tau] = (MLT^{-2})(L)(1) = ML^2T^{-2}}\)."
        ]
    },
    {
        "num": 3, "session": "s1", "level": "Básico", "topic": "Energía mecánica",
        "statement": r"Determina la ecuación dimensional de la energía potencial gravitatoria \(E_p = mgh\) (donde \(m\) es masa, \(g\) gravedad y \(h\) altura) y compárala con la energía cinética \(E_c = \frac{1}{2}mv^2\).",
        "hint": r"La aceleración de la gravedad \(g\) tiene dimensión de aceleración: \([g] = LT^{-2}\).",
        "steps": [
            r"\([E_p] = [m][g][h] = M(LT^{-2})(L) = ML^2T^{-2}\).",
            r"\([E_c] = [\frac{1}{2}][m][v]^2 = (1)M(LT^{-1})^2 = ML^2T^{-2}\).",
            r"Resultado: \(\boxed{[E_p] = [E_c] = ML^2T^{-2}}\). Toda forma de energía comparte la misma dimensión."
        ]
    },
    {
        "num": 4, "session": "s1", "level": "Básico", "topic": "Fluidos",
        "statement": r"La presión hidrostática en el fondo de un recipiente viene dada por \(P = \rho g h\), donde \(\rho\) es densidad del líquido, \(g\) gravedad y \(h\) profundidad. Halla \([P]\).",
        "hint": r"La densidad es masa sobre volumen: \([\rho] = ML^{-3}\).",
        "steps": [
            r"Expresamos dimensionalmente: \([P] = [\rho][g][h]\).",
            r"Sustituimos: \([P] = (ML^{-3})(LT^{-2})(L) = M L^{-3+1+1} T^{-2}\).",
            r"Resultado: \(\boxed{[P] = ML^{-1}T^{-2}}\) (Unidad SI: pascal, \(\text{Pa}\))."
        ]
    },
    {
        "num": 5, "session": "s1", "level": "Básico", "topic": "Caudal",
        "statement": r"El caudal volumétrico \(Q\) de una tubería se define como \(Q = \frac{V}{t}\) (volumen por unidad de tiempo), o también \(Q = A \cdot v\) (área por rapidez). Comprueba ambas expresiones.",
        "hint": r"\([V] = L^3\) y \([A] = L^2\).",
        "steps": [
            r"Primera fórmula: \([Q] = \frac{[V]}{[t]} = \frac{L^3}{T} = L^3T^{-1}\).",
            r"Segunda fórmula: \([Q] = [A][v] = (L^2)(LT^{-1}) = L^3T^{-1}\).",
            r"Conclusión: \(\boxed{[Q] = L^3T^{-1}}\). Ambas expresiones son dimensionalmente consistentes."
        ]
    },

    # ================= SESIÓN 2: HOMOGENEIDAD Y PROPIEDADES =================
    {
        "num": 6, "session": "s2", "level": "Intermedio", "topic": "Principio de homogeneidad",
        "statement": r"En la ecuación dimensionalmente correcta \(x = A + Bt + \frac{1}{2}Ct^2\), donde \(x\) es posición y \(t\) es tiempo, halla \([A]\), \([B]\), \([C]\) y la dimensión de \(\frac{A \cdot C}{B^2}\).",
        "hint": r"Por homogeneidad, cada término sumado debe tener dimensión \([x] = L\).",
        "steps": [
            r"\([A] = [x] = L\).",
            r"\([Bt] = L \implies [B]T = L \implies [B] = LT^{-1}\).",
            r"\([\frac{1}{2}Ct^2] = L \implies [C]T^2 = L \implies [C] = LT^{-2}\).",
            r"Calculamos la razón: \(\left[\frac{A\cdot C}{B^2}\right] = \frac{L \cdot LT^{-2}}{(LT^{-1})^2} = \frac{L^2T^{-2}}{L^2T^{-2}} = \boxed{1}\) (adimensional)."
        ]
    },
    {
        "num": 7, "session": "s2", "level": "Intermedio", "topic": "Radicales y homogeneidad",
        "statement": r"En la ecuación física correcta \(v = \sqrt{A h + B}\), donde \(v\) es rapidez y \(h\) es altura, determina las dimensiones de \(A\) y \(B\).",
        "hint": r"Eleva al cuadrado ambos miembros antes de aplicar el principio de homogeneidad: \(v^2 = Ah + B\).",
        "steps": [
            r"Elevando al cuadrado: \(v^2 = Ah + B\). Como \([v] = LT^{-1}\), entonces \([v^2] = L^2T^{-2}\).",
            r"Por homogeneidad, \([Ah] = [B] = [v^2] = L^2T^{-2}\).",
            r"Para \(A\): \([A]L = L^2T^{-2} \implies \boxed{[A] = LT^{-2}}\) &nbsp;y&nbsp; \(\boxed{[B] = L^2T^{-2}}\)."
        ]
    },
    {
        "num": 8, "session": "s2", "level": "Intermedio", "topic": "Ondas y trigonometría",
        "statement": r"Una onda mecánica se describe mediante \(y = A\sin(\omega t - kx)\), donde \(y\) y \(x\) son longitudes y \(t\) es tiempo. Halla \([A]\), \([\omega]\), \([k]\) y \([\omega / k]\).",
        "hint": r"El argumento completo \((\omega t - kx)\) debe ser adimensional, igual que \(\sin(\omega t - kx)\).",
        "steps": [
            r"Como \([\sin(\omega t - kx)] = 1\), se cumple \([A] = [y] = L\).",
            r"Dentro del seno: \([\omega t] = 1 \implies [\omega] = T^{-1}\), y \([kx] = 1 \implies [k] = L^{-1}\).",
            r"Cociente: \(\left[\frac{\omega}{k}\right] = \frac{T^{-1}}{L^{-1}} = \boxed{LT^{-1}}\) (¡representa la velocidad de propagación de la onda!)."
        ]
    },
    {
        "num": 9, "session": "s2", "level": "Intermedio", "topic": "Función exponencial",
        "statement": r"La presión en cierto proceso varía según \(P = P_0 e^{-\alpha t^2}\), donde \(P\) y \(P_0\) son presiones y \(t\) es tiempo. Determina \([\alpha]\).",
        "hint": r"Todo exponente de una potencia o base \(e\) debe ser adimensional: \([-\alpha t^2] = 1\).",
        "steps": [
            r"Igualamos la dimensión del exponente a la unidad: \([-\alpha t^2] = 1\).",
            r"Como \([-1] = 1\) y \([t^2] = T^2\), tenemos \([\alpha] T^2 = 1\).",
            r"Resultado: \(\boxed{[\alpha] = T^{-2}}\)."
        ]
    },
    {
        "num": 10, "session": "s2", "level": "Intermedio", "topic": "Ecuación de Bernoulli",
        "statement": r"Comprueba si la ecuación de Bernoulli para un fluido ideal, \(p + \frac{1}{2}\rho v^2 + \rho g h = \text{cte}\), cumple el principio de homogeneidad dimensional.",
        "hint": r"Verifica que los tres sumandos del lado izquierdo tengan la misma dimensión que la presión \(p\).",
        "steps": [
            r"Término 1 (presión): \([p] = ML^{-1}T^{-2}\).",
            r"Término 2: \([\frac{1}{2}\rho v^2] = (1)(ML^{-3})(LT^{-1})^2 = ML^{-3}L^2T^{-2} = ML^{-1}T^{-2}\).",
            r"Término 3: \([\rho g h] = (ML^{-3})(LT^{-2})(L) = ML^{-1}T^{-2}\). Todos coinciden: \(\boxed{\text{Es homogénea}}\)."
        ]
    },

    # ================= SESIÓN 3: NIVEL ADMISIÓN =================
    {
        "num": 11, "session": "s3", "level": "Avanzado", "topic": "Ley de Stokes",
        "statement": r"Una esfera pequeña de radio \(r\) que se mueve con rapidez \(v\) en un fluido experimenta una fuerza viscosa \(F = 6\pi\eta r v\). Halla la dimensión de la viscosidad dinámica \(\eta\).",
        "hint": r"Despeja \(\eta\) y recuerda que \([6\pi] = 1\).",
        "steps": [
            r"Despejamos: \(\eta = \frac{F}{6\pi r v} \implies [\eta] = \frac{[F]}{[6\pi][r][v]}\).",
            r"Sustituimos: \([\eta] = \frac{MLT^{-2}}{(1)(L)(LT^{-1})} = \frac{MLT^{-2}}{L^2T^{-1}}\).",
            r"Resultado: \(\boxed{[\eta] = ML^{-1}T^{-1}}\) (Unidad SI: \(\text{Pa}\cdot\text{s}\))."
        ]
    },
    {
        "num": 12, "session": "s3", "level": "Avanzado", "topic": "Electrostática (7 magnitudes SI)",
        "statement": r"En la ley de Coulomb \(F = k_e \frac{q_1 q_2}{r^2}\), la carga eléctrica es \(q = I \cdot t\) (corriente por tiempo). Determina la ecuación dimensional de \(k_e\) en función de \(M, L, T, I\).",
        "hint": r"Como \(q = I \cdot t\), su dimensión es \([q] = IT\).",
        "steps": [
            r"Despejamos \(k_e\): \(k_e = \frac{F \cdot r^2}{q_1 q_2}\).",
            r"Sustituimos \([F] = MLT^{-2}\), \([r^2] = L^2\) y \([q_1 q_2] = (IT)(IT) = I^2 T^2\).",
            r"Operamos: \([k_e] = \frac{(MLT^{-2})(L^2)}{I^2 T^2} = \boxed{ML^3T^{-4}I^{-2}}\)."
        ]
    },
    {
        "num": 13, "session": "s3", "level": "Avanzado", "topic": "Gases reales (Van der Waals)",
        "statement": r"En la ecuación de Van der Waals \(\left(P + \frac{a}{V^2}\right)(V - b) = nRT\), donde \(P\) es presión y \(V\) volumen, determina \([a]\) y \([b]\).",
        "hint": r"Aplica el principio de homogeneidad dentro de cada paréntesis por separado.",
        "steps": [
            r"En \((V - b)\): para poder restar, \(\boxed{[b] = [V] = L^3}\).",
            r"En \(\left(P + \frac{a}{V^2}\right)\): debe cumplirse \(\left[\frac{a}{V^2}\right] = [P] = ML^{-1}T^{-2}\).",
            r"Despejamos \(a\): \([a] = [P][V]^2 = (ML^{-1}T^{-2})(L^3)^2 = \boxed{ML^5T^{-2}}\)."
        ]
    },
    {
        "num": 14, "session": "s3", "level": "Avanzado", "topic": "Despeje tipo admisión",
        "statement": r"En la expresión dimensionalmente correcta \(E = \frac{A v^2}{B + D t}\), \(E\) es energía, \(v\) rapidez y \(t\) tiempo. Si \([D] = L\), halla \([B]\) y \([A]\).",
        "hint": r"Primero iguala las dimensiones de los términos del denominador \(B + Dt\).",
        "steps": [
            r"Por homogeneidad en el denominador: \([B] = [D][t] = L \cdot T = \boxed{LT}\).",
            r"Luego, \([E] = \frac{[A][v]^2}{[B]} \implies ML^2T^{-2} = \frac{[A](L^2T^{-2})}{LT}\).",
            r"Despejamos \(A\): \([A] = \frac{(ML^2T^{-2})(LT)}{L^2T^{-2}} = \boxed{MLT}\)."
        ]
    },
    {
        "num": 15, "session": "s3", "level": "Avanzado", "topic": "Identificación de magnitud",
        "statement": r"Halla la ecuación dimensional de \(K = \frac{F \cdot v}{a}\) (donde \(F\) es fuerza, \(v\) velocidad y \(a\) aceleración) e indica a qué magnitud física conocida equivale.",
        "hint": r"Simplifica los exponentes de \(M, L, T\) y compara con la tabla de Mecánica.",
        "steps": [
            r"Sustituimos: \([K] = \frac{(MLT^{-2})(LT^{-1})}{LT^{-2}}\).",
            r"Simplificando \(LT^{-2}\) del numerador y denominador: \([K] = \boxed{MLT^{-1}}\).",
            r"Equivale a la <strong>cantidad de movimiento</strong> (\(p = mv\)) o al <strong>impulso</strong> (\(I = Ft\))."
        ]
    },

    # ================= SESIÓN 4: RAYLEIGH Y RETOS INTEGRADORES =================
    {
        "num": 16, "session": "s4", "level": "Rayleigh", "topic": "Ondas en cuerda tensa",
        "statement": r"La rapidez \(v\) de una onda en una cuerda depende de la tensión \(F\) y de la densidad lineal \(\mu = \frac{m}{l}\). Usando \(v = k F^a \mu^b\) (\([k]=1\)), deduce la fórmula.",
        "hint": r"Primero obtén \([\mu] = \frac{[m]}{[l]} = ML^{-1}\) y luego iguala exponentes de \(M, L, T\).",
        "steps": [
            r"Dimensiones: \([v] = LT^{-1}\), \([F] = MLT^{-2}\), \([\mu] = ML^{-1}\).",
            r"Sustituimos: \(M^0 L^1 T^{-1} = (MLT^{-2})^a (ML^{-1})^b = M^{a+b} L^{a-b} T^{-2a}\).",
            r"Igualando: \(-2a = -1 \implies a = \frac{1}{2}\); y \(a+b = 0 \implies b = -\frac{1}{2}\) (verifica \(a-b = 1\)).",
            r"Fórmula deducida: \(\boxed{v = k\sqrt{\frac{F}{\mu}}}\) (la física exacta da \(k = 1\))."
        ]
    },
    {
        "num": 17, "session": "s4", "level": "Rayleigh", "topic": "Fuerza centrípeta",
        "statement": r"Mediante el método de Rayleigh, deduce cómo depende la fuerza centrípeta \(F_c\) de la masa \(m\), la rapidez tangencial \(v\) y el radio \(R\), suponiendo \(F_c = k m^a v^b R^c\).",
        "hint": r"Iguala \(MLT^{-2} = M^a (LT^{-1})^b L^c\).",
        "steps": [
            r"Agrupamos potencias: \(M^1 L^1 T^{-2} = M^a L^{b+c} T^{-b}\).",
            r"Sistema: \(a = 1\); \(-b = -2 \implies b = 2\); \(b + c = 1 \implies 2 + c = 1 \implies c = -1\).",
            r"Resultado: \(\boxed{F_c = k \frac{mv^2}{R}}\) (con \(k = 1\) en la teoría)."
        ]
    },
    {
        "num": 18, "session": "s4", "level": "Rayleigh + Crítica", "topic": "Alcance / Altura máxima",
        "statement": r"Un proyectil lanzado verticalmente alcanza altura máxima \(h_{\max} = k v_0^a g^b\). Halla \(a\) y \(b\), y explica qué limitación del análisis dimensional impide hallar \(k = \frac{1}{2}\).",
        "hint": r"Iguala \(L = (LT^{-1})^a (LT^{-2})^b\).",
        "steps": [
            r"\(L^1 T^0 = L^{a+b} T^{-a-2b} \implies \begin{cases} a+b = 1 \\ -a-2b = 0 \implies a = -2b \end{cases}\).",
            r"Resolviendo: \(-2b + b = 1 \implies b = -1\) y \(a = 2\), luego \(\boxed{h_{\max} = k\frac{v_0^2}{g}}\).",
            r"Limitación: Como \([k]=1\), el análisis dimensional no distingue \(k=1/2\) de cualquier otro número puro ni detecta factores como \(\sin^2\theta\) en tiro parabólico."
        ]
    },
    {
        "num": 19, "session": "s4", "level": "Rayleigh", "topic": "Oscilador armónico",
        "statement": r"La energía total \(E\) de un oscilador depende de su masa \(m\), su frecuencia angular \(\omega\) (\([\omega] = T^{-1}\)) y su amplitud \(A\) (\([A] = L\)). Halla \(E = k m^a \omega^b A^c\).",
        "hint": r"Recuerda que \([E] = ML^2T^{-2}\).",
        "steps": [
            r"Planteamos: \(M^1 L^2 T^{-2} = M^a (T^{-1})^b L^c = M^a L^c T^{-b}\).",
            r"Comparando exponentes directamente: \(a = 1\), \(c = 2\) y \(-b = -2 \implies b = 2\).",
            r"Resultado: \(\boxed{E = k m \omega^2 A^2}\) (en un oscilador ideal, \(k = \frac{1}{2}\))."
        ]
    },
    {
        "num": 20, "session": "s4", "level": "Reto Integrador", "topic": "Sistema de unidades alternativo",
        "statement": r"Imagina un sistema de unidades donde las magnitudes fundamentales fueran <strong>Fuerza (\(F\))</strong>, <strong>Velocidad (\(V\))</strong> y <strong>Tiempo (\(T\))</strong>. Expresa las dimensiones de la <strong>Masa (\(M\))</strong> y la <strong>Densidad (\(\rho\))</strong> en función de \(F, V, T\).",
        "hint": r"Usa \(F = m a = m \frac{V}{T}\) para despejar \(M\), y recuerda que \(L = V \cdot T\).",
        "steps": [
            r"De \(F = m \cdot a = m \cdot \frac{V}{T}\), despejamos la masa: \(\boxed{[M] = F V^{-1} T}\).",
            r"La longitud en este sistema es \([L] = [V][T] = VT\), por lo que el volumen es \([L^3] = V^3 T^3\).",
            r"Para la densidad \(\rho = \frac{m}{L^3}\): \([\rho] = \frac{F V^{-1} T}{V^3 T^3} = \boxed{F V^{-4} T^{-2}}\)."
        ]
    }
]
