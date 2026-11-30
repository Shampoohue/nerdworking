CREATE TABLE IF NOT EXISTS usuario(
    matricula INTEGER UNIQUE NOT NULL CHECK(matricula > 0),
    nombres TEXT NOT NULL, 
    apepaterno TEXT NOT NULL,
    apematerno TEXT DEFAULT '',
    semestre INTEGER DEFAULT 1,
    carrera TEXT NOT NULL CHECK(carrera IN ('Arquitectura', 'Ing. Agrónomo', 'Ing. Biomédica', 'Ing. Civil', 'Ing. en Ciencias Ambientales', 'Ing. en Energías Renovables', 'Ing. en Materiales', 'Ing. en Semiconductores', 'Ing. en Sistemas de Información', 'Ing. en Tecnología Electrónica', 'Ing. Industrial y de Sistemas', 'Ing. Mecatrónica', 'Ing. Metalúrgica', 'Ing. Minero', 'Ing. Químico', 'Lic. de Químico en Alimentos', 'Lic. en Administración', 'Lic. en Administración Pública', 'Lic. en Antropología', 'Lic. en Artes Escénicas', 'Lic. en Artes Plásticas', 'Lic. en Biología', 'Lic. en Ciencias de la Computación', 'Lic. en Ciencias de la Comunicación', 'Lic. en Ciencias Genómicas', 'Lic. en Ciencias Nutricionales', 'Lic. en Contaduría Pública', 'Lic. en Cultura Física y Deporte', 'Lic. en Derecho', 'Lic. en Diseño Gráfico', 'Lic. en Economía', 'Lic. en Educación', 'Lic. en Enfermería', 'Lic. en Enseñanza del Inglés', 'Lic. en Finanzas', 'Lic. en Física', 'Lic. en Física Médica', 'Lic. en Fisioterapia', 'Lic. en Geología', 'Lic. en Historia', 'Lic. en Lingüística', 'Lic. en Literaturas Hispánicas', 'Lic. en Logística', 'Lic. en Matemáticas', 'Lic. en Mercadotecnia', 'Lic. en Música', 'Lic. en Negocios y Comercio Internacionales', 'Lic. en Odontología', 'Lic. en Psicología', 'Lic. en Química', 'Lic. en Seguridad Pública', 'Lic. en Sociología', 'Lic. en Sustentabilidad', 'Lic. en Trabajo Social', 'Lic. en Turismo', 'Medicina', 'Médico Veterinario Zootecnista', 'Químico Biólogo Clínico')),
    correo TEXT AS (CONCAT('a', matricula, '@unison.mx')) STORED,
    psswrd TEXT NOT NULL,
    adminuser INTEGER CHECK(adminuser IN (0, 1)) DEFAULT 0
);

CREATE TABLE IF NOT EXISTS everyman(
    id INTEGER PRIMARY KEY,
    tipo TEXT CHECK(tipo IN ('Post', 'Anuncio', 'Perfil', 'Respuesta')) NOT NULL,
    titulo TEXT NOT NULL, 
    body TEXT NOT NULL,
    creator INTEGER DEFAULT NULL,
    imgfile TEXT DEFAULT NULL,
    edited INTEGER CHECK(edited IN (0, 1)) DEFAULT 0, 
    aceptable INTEGER CHECK(aceptable IN (0, 1)) DEFAULT 0,
    FOREIGN KEY (creator) REFERENCES usuario(matricula) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS tiempo(
    año INTEGER NOT NULL CHECK(año > 1900),
    mes INTEGER NOT NULL CHECK(mes > 0 AND mes <= 12),
    dia INTEGER NOT NULL CHECK(dia > 0 AND dia <= 31),
    hora INTEGER NOT NULL CHECK(hora >= 0 AND hora <= 23),
    min INTEGER NOT NULL CHECK(min >= 0 AND min <= 59),
    seg INTEGER NOT NULL CHECK(seg >= 0 AND seg <= 59),
    everyman INTEGER NOT NULL,
    FOREIGN KEY (everyman) REFERENCES everyman(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS tags(
    id INTEGER PRIMARY KEY,
    term TEXT NOT NULL,
    tsuku INTEGER NOT NULL,
    FOREIGN KEY (tsuku) REFERENCES everyman(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS interes (
    post INTEGER NOT NULL,
    user INTEGER NOT NULL,
    interesado INTEGER DEFAULT 1,
    PRIMARY KEY (post, user),
    FOREIGN KEY (post) REFERENCES everyman(id) ON DELETE CASCADE,
    FOREIGN KEY (user) REFERENCES usuario(matricula) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS frommetoyou (
    id INTEGER PRIMARY KEY,
    mywords TEXT NOT NULL,
    imgfile TEXT DEFAULT '',
    talker INTEGER NOT NULL,
    listener INTEGER NOT NULL,
    FOREIGN KEY (talker) REFERENCES user(matricula) ON DELETE CASCADE,
    FOREIGN KEY (listener) REFERENCES user(matricula) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS notif (
    post INTEGER NOT NULL,
    user INTEGER NOT NULL,
    descr TEXT NOT NULL,
    checked INTEGER CHECK(checked IN (0, 1)) DEFAULT 0, 
    FOREIGN KEY (post) REFERENCES everyman(id) ON DELETE CASCADE,
    FOREIGN KEY (user) REFERENCES usuario(matricula) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS respuesta (
    response INTEGER NOT NULL,
    responded INTEGER NOT NULL,
    FOREIGN KEY (response) REFERENCES everyman(id) ON DELETE CASCADE,
    FOREIGN KEY (responded) REFERENCES everyman(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS amistad (
    friend1 INTEGER NOT NULL,
    friend2 INTEGER NOT NULL,
    aceptada1 INTEGER CHECK(aceptada1 IN (0, 1)) DEFAULT 1,
    aceptada2 INTEGER CHECK(aceptada2 IN (0, 1)) DEFAULT 0,
    checked1 INTEGER CHECK(checked1 IN (0, 1)) DEFAULT 1,
    checked2 INTEGER CHECK(checked2 IN (0, 1)) DEFAULT 1,
    FOREIGN KEY (friend1) REFERENCES usuario(matricula) ON DELETE CASCADE,
    FOREIGN KEY (friend2) REFERENCES usuario(matricula) ON DELETE CASCADE
);

CREATE TRIGGER IF NOT EXISTS deleteresponses
AFTER DELETE ON respuesta
BEGIN
    DELETE FROM everyman WHERE tipo = 'Respuesta' AND id = OLD.id;
END;