from app.extensions import db

class BaseModel:
    """模型基础类，提供通用的CRUD方法"""
    
    def save(self):
        """保存对象"""
        db.session.add(self)
        db.session.commit()
        return self
    
    def update(self, **kwargs):
        """更新对象"""
        for key, value in kwargs.items():
            setattr(self, key, value)
        db.session.commit()
        return self
    
    def delete(self):
        """删除对象"""
        db.session.delete(self)
        db.session.commit()
        return True