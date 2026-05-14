-- ============================================================
-- 「星绪」V1 数据库建表脚本
-- 适配: MySQL 8.0+
-- 字符集: utf8mb4
-- ============================================================

-- 创建数据库
CREATE DATABASE IF NOT EXISTS stellar_muse
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE stellar_muse;

-- ============================================================
-- 1. 用户表
-- ============================================================
CREATE TABLE IF NOT EXISTS users (
    id          INT             NOT NULL AUTO_INCREMENT  COMMENT '主键',
    openid      VARCHAR(128)    NOT NULL                 COMMENT '微信 openid（唯一标识）',
    nickname    VARCHAR(64)     NOT NULL DEFAULT ''      COMMENT '用户昵称',
    avatar      VARCHAR(512)    NOT NULL DEFAULT ''      COMMENT '头像 URL',
    create_time DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    PRIMARY KEY (id),
    UNIQUE KEY uk_openid (openid)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';

-- ============================================================
-- 2. 情绪表
-- 设计说明：
--   - tag: 文档中提到"选择心情标签"，但数据库规范中遗漏此字段，已补充
--   - like_count: 冗余字段，避免每次查询时 COUNT(likes)，写入时同步维护
--   - emotion_type / emotion_color / ai_summary: 由 AI 分析后回填
-- ============================================================
CREATE TABLE IF NOT EXISTS emotions (
    id              INT             NOT NULL AUTO_INCREMENT  COMMENT '主键',
    user_id         INT             NOT NULL                 COMMENT '发布用户 ID',
    content         TEXT            NOT NULL                 COMMENT '情绪文本内容',
    tag             VARCHAR(32)     DEFAULT NULL             COMMENT '用户选择的心情标签（如：工作、感情、家庭）',
    emotion_type    VARCHAR(32)     NOT NULL DEFAULT ''      COMMENT 'AI 分析的情绪类型',
    emotion_color   VARCHAR(16)     NOT NULL DEFAULT '#888888' COMMENT '情绪对应 HEX 颜色',
    ai_summary      VARCHAR(512)    NOT NULL DEFAULT ''      COMMENT 'AI 生成的共情总结',
    like_count      INT             NOT NULL DEFAULT 0       COMMENT '点赞数（冗余，写入时维护）',
    create_time     DATETIME        NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '发布时间',
    PRIMARY KEY (id),
    INDEX idx_user_id (user_id),
    INDEX idx_create_time (create_time),
    INDEX idx_emotion_type (emotion_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='情绪表';

-- ============================================================
-- 3. 点赞表
-- 设计说明：
--   - 唯一约束保证同一用户对同一情绪最多点赞一次
--   - 点赞/取消通过插入/删除记录实现，同步更新 emotions.like_count
-- ============================================================
CREATE TABLE IF NOT EXISTS likes (
    id          INT         NOT NULL AUTO_INCREMENT  COMMENT '主键',
    user_id     INT         NOT NULL                 COMMENT '点赞用户 ID',
    emotion_id  INT         NOT NULL                 COMMENT '被点赞情绪 ID',
    create_time DATETIME    NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '点赞时间',
    PRIMARY KEY (id),
    UNIQUE KEY uq_user_emotion (user_id, emotion_id),
    INDEX idx_emotion_id (emotion_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='点赞表';
