INSERT INTO usuario (matricula, nombres, apepaterno, apematerno, semestre, carrera, psswrd, adminuser) VALUES
(224204735, 'Leonardo', 'Montaño', 'Lares', 5, 'Ing. en Sistemas de Información', 'wagooguspassword', 1),
(224211540, 'Gerardo', 'Tapia', 'Fimbres', 5, 'Ing. en Sistemas de Información', 'shampoopassword', 1),
(224205962, 'Andrea Guadalupe', 'López', 'González', 5, 'Ing. en Sistemas de Información', 'geraldog', 1);

INSERT INTO everyman (tipo, titulo, body, creator, imgfile, aceptable) VALUES
('Post', 'Ayudenme con mi proyecto', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.', 224211540, NULL, 1),
('Perfil', 'Gerardo Tapia Fimbres', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.', 224211540,'img/gelato.jpg', 1),
('Perfil', 'Leonardo Montaño Lares', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.', 224204735,'img/shaya.png', 1),
('Respuesta', '', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.', 224204735, NULL, 1),
('Post', 'Proyecto de estadisticas de diabetes', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.', 224204735, 'img/icon.png', 1);

INSERT INTO everyman (tipo, titulo, body, aceptable) VALUES
('Anuncio', '2026 NASA Space Apps Challenge', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.', 1);

INSERT INTO everyman (tipo, titulo, body, creator, imgfile, aceptable) VALUES
('Perfil', 'Andy', 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.', 224205962, 'img/andy.jpg', 1);

INSERT INTO tags (term, tsuku) VALUES
('Python', 1), ('Flask', 1), ('JavaScript', 1), ('SQLite', 1), ('CSS', 1), ('HTML', 1),
('HTML', 2), ('CSS', 2), ('PostgreSQL', 2), ('MySQL', 2), ('Ubuntu', 2), ('VirtualBox', 2),
('Java', 3), ('Python', 3), ('HTML', 3), ('CSS', 3), ('JavaScript', 3), ('C', 3), ('GDscript/Godot', 3),
('PHP', 5), ('HTML', 5), ('CSS', 5), ('JavaScript', 5), ('MySQL', 5), ('Python', 5), ('Panda Python', 5),
('JavaScript', 6), ('HTML', 6), ('Python', 6);

INSERT INTO tiempo (año, mes, dia, hora, min, seg, everyman) VALUES
(2026, 11, 13, 16, 43, 20, 1),
(2026, 11, 14, 10, 5, 50, 4),
(2026, 11, 15, 13, 12, 25, 5),
(2026, 9, 2, 12, 30, 30, 6);

INSERT INTO respuesta (response, responded) VALUES (4, 1);

INSERT INTO interes (post, user) VALUES 
(5, 224211540), (1, 224204735);

INSERT INTO notif (post, user, descr) VALUES (1, 224204735, "notificacion de prueba");

INSERT INTO amistad (friend1, friend2, aceptada1, aceptada2, checked1) VALUES 
(224204735, 224211540, 1, 1, 0),
(224204735, 224205962, 0, 1, 1);

INSERT INTO frommetoyou (mywords, talker, listener) VALUES 
("mensaje de prueba", 224211540, 224204735);