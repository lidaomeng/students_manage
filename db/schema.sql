-- ============================================================
-- 学生信息管理系统 数据库脚本
-- 数据库: MySQL 8.0+
-- 字符集: utf8mb4
-- 排序规则: utf8mb4_unicode_ci
-- ============================================================

-- 创建数据库
CREATE DATABASE IF NOT EXISTS students_manage
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE students_manage;

-- ============================================================
-- 用户表 (users)
-- ============================================================
CREATE TABLE IF NOT EXISTS `users` (
  `id`           INT UNSIGNED    NOT NULL AUTO_INCREMENT     COMMENT '主键ID',
  `username`     VARCHAR(50)     NOT NULL                    COMMENT '用户名（唯一）',
  `email`        VARCHAR(100)    NOT NULL                    COMMENT '邮箱（唯一）',
  `password_hash` VARCHAR(255)   NOT NULL                    COMMENT '密码哈希（bcrypt）',
  `is_active`    TINYINT(1)      NOT NULL DEFAULT 1          COMMENT '是否激活：1-是 0-否',
  `created_at`   DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP    COMMENT '创建时间',
  `updated_at`   DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                 ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_username` (`username`),
  UNIQUE KEY `uk_email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';


-- ============================================================
-- 学生表 (students)
-- ============================================================
CREATE TABLE IF NOT EXISTS `students` (
  `id`              INT UNSIGNED    NOT NULL AUTO_INCREMENT       COMMENT '主键ID',
  `student_no`      VARCHAR(30)     NOT NULL                      COMMENT '学号（全局唯一）',
  `name`            VARCHAR(50)     NOT NULL                      COMMENT '姓名',
  `gender`          ENUM('male','female','other') NULL DEFAULT NULL COMMENT '性别：male-男 female-女 other-其他',
  `birth_date`      DATE            NULL DEFAULT NULL             COMMENT '出生日期',
  `phone`           VARCHAR(20)     NULL DEFAULT NULL             COMMENT '手机号',
  `email`           VARCHAR(100)    NULL DEFAULT NULL             COMMENT '邮箱',
  `address`         VARCHAR(255)    NULL DEFAULT NULL             COMMENT '家庭地址',
  `class_name`      VARCHAR(50)     NULL DEFAULT NULL             COMMENT '班级',
  `major`           VARCHAR(100)    NULL DEFAULT NULL             COMMENT '专业',
  `grade`           VARCHAR(20)     NULL DEFAULT NULL             COMMENT '年级（如：2024级）',
  `enrollment_date` DATE            NULL DEFAULT NULL             COMMENT '入学日期',
  `status`          ENUM('active','graduated','suspended','withdrawn')
                                    NOT NULL DEFAULT 'active'     COMMENT '状态：active-在读 graduated-已毕业 suspended-休学 withdrawn-退学',
  `created_at`      DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP    COMMENT '创建时间',
  `updated_at`      DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP
                                    ON UPDATE CURRENT_TIMESTAMP   COMMENT '更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_student_no` (`student_no`),
  KEY `idx_name` (`name`),
  KEY `idx_class_name` (`class_name`),
  KEY `idx_major` (`major`),
  KEY `idx_grade` (`grade`),
  KEY `idx_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='学生信息表';


-- ============================================================
-- 初始化测试数据（可选，开发环境使用）
-- ============================================================

-- 初始管理员用户
-- 密码明文: Admin@123456，使用 bcrypt 生成的哈希值（示例，实际应通过程序生成）
-- 密码明文: Admin@123456
INSERT INTO `users` (`username`, `email`, `password_hash`) VALUES
('admin', 'admin@example.com', '$2b$12$mk1rXJAA.av2PFYACdqiu.tiRPFejxDqqL1PQon96Ur1vF96BcCJW');

-- 测试学生数据
INSERT INTO `students` (`student_no`, `name`, `gender`, `birth_date`, `phone`, `email`, `class_name`, `major`, `grade`, `enrollment_date`, `status`) VALUES
('2024001', '张三', 'male',   '2005-03-15', '13800138001', 'zhangsan@example.com', '计算机2401班', '软件工程', '2024级', '2024-09-01', 'active'),
('2024002', '李四', 'female', '2005-07-22', '13800138002', 'lisi@example.com',     '计算机2401班', '软件工程', '2024级', '2024-09-01', 'active'),
('2024003', '王五', 'male',   '2004-11-08', '13800138003', NULL,                   '电子2401班',   '电子信息', '2024级', '2024-09-01', 'active'),
('2023001', '赵六', 'female', '2004-01-30', '13800138004', 'zhaoliu@example.com',  '计算机2301班', '计算机科学', '2023级', '2023-09-01', 'active'),
('2022001', '陈七', 'male',   '2003-05-18', NULL,          NULL,                   '软件2201班',   '软件工程', '2022级', '2022-09-01', 'graduated');
