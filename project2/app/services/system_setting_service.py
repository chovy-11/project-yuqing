from app.models.system_setting import SystemSetting
from app.extensions import db

class SystemSettingService:
    """系统设置服务"""
    
    @staticmethod
    def get_setting(key):
        """获取单个系统设置"""
        return SystemSetting.query.filter_by(key=key).first()
    
    @staticmethod
    def get_all_settings():
        """获取所有系统设置"""
        return SystemSetting.query.all()
    
    @staticmethod
    def update_setting(key, value, description=None):
        """更新系统设置，如果不存在则创建"""
        setting = SystemSetting.query.filter_by(key=key).first()
        if setting:
            setting.value = value
            if description:
                setting.description = description
        else:
            setting = SystemSetting(
                key=key,
                value=value,
                description=description
            )
            db.session.add(setting)
        db.session.commit()
        return setting
    
    @staticmethod
    def delete_setting(key):
        """删除系统设置"""
        setting = SystemSetting.query.filter_by(key=key).first()
        if setting:
            db.session.delete(setting)
            db.session.commit()
            return True
        return False
    
    @staticmethod
    def update_settings(settings_dict):
        """批量更新系统设置"""
        results = []
        for key, value in settings_dict.items():
            if isinstance(value, dict):
                setting_value = value.get('value')
                description = value.get('description')
                results.append(SystemSettingService.update_setting(key, setting_value, description))
            else:
                results.append(SystemSettingService.update_setting(key, value))
        return results