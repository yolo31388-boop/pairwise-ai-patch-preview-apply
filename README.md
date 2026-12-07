# pairwise-ai-patch-preview-apply

## 领域

应用开发

## 主题

AI 代码补丁预览与应用回滚

## 说明

应用按事务、定位按锚点、取消按快照。

## 目录

- `ai/__init__.py`
- `ai/patchapply.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_patchapply.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
