INSERT INTO users (username, password, role, balance) VALUES 
('danil', 'danil123', 'user', 1337),
('tima', 'tima123', 'user', 1500),
('milana', 'milana123', 'user', 2000),
('admin', 'admin123', 'admin', 999999);

INSERT INTO contacts (slug, name, description, balance) VALUES 
('pushok_cyberbez', 'Пушок "Кибербез"', 'Хранит пароль на стикере, но всем советует MFA.', 12500),
('gus_frinkusha', 'Gus Фринкуша', 'Премиум-клиент, баланс 999999 CatCoins, неясно откуда.', 999999),
('sir_kotil', 'Сэр Котил', 'Проиграл всё в мяузино.', 0),
('barsuk', 'Барсук', 'Не переводить на воду, потратит всё на валерьянку.', 404),
('soul_goodcat', 'Соул Гудкэт', 'Лучше звоните.', 777);

INSERT INTO transactions (sender_username, recipient_name, amount, comment) VALUES 
('admin', 'danil', 1337, 'Welcome bonus'),
('admin', 'tima', 1500, 'Welcome bonus'),
('admin', 'milana', 2000, 'Welcome bonus');
