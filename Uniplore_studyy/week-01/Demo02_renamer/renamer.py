import click  # 命令行接口
from loguru import logger  # 日志记录
from pydantic import BaseModel, Field, field_validator  # 数据校验
from pathlib import Path  # 路径处理


class RenameConfig(BaseModel):
    target_dir: Path = Field(..., description="需要重命名的文件夹")
    prefix: str = Field("rename_", description="新文件名的前缀")
    extension: str = Field("txt", description="要处理的文件后缀(不带点)")

    @field_validator("target_dir")
    @classmethod
    def is_dir_exist(cls, v):
        if not v.exists():
            raise ValueError(f"{v} 该文件不存在")
        if not v.is_dir():
            raise ValueError(f"{v} 不是一个文件夹的路径")
        return v

    @field_validator("extension")
    @classmethod
    def is_extension_right(cls, v):
        return v.lstrip('.')


def do_rename(config: RenameConfig):
    pattern = f"*.{config.extension}"
    files = list(config.target_dir.glob(pattern))
    if not files:
        logger.warning(f"在{config.target_dir}中没有找到 .{config.extension}的文件")
        return
    # 找到文件了 开始排序
    files.sort()
    logger.info(f"共找到{len(files)}个文件,开始批量重命名...")

    for i, old_path in enumerate(files, start=1):
        new_name = f"{config.prefix}_{i:03d}.{config.extension}"
        new_path = config.target_dir / new_name

        if new_path.exists():
            logger.warning(f"跳过:{old_path.name}(目标文件名{new_name}已存在")
            continue

        # 执行重命名
        old_path.rename(new_path)
        logger.info(f"完成: {old_path.name} -> {new_name}")

    logger.success("批量重命名成功!")


@click.group()
def cli():
    pass

@cli.command()
@click.argument('folder')
@click.option('--prefix', '-p', default="file_", show_default=True, help='文件名前缀')
@click.option('--extension', '-e', default='txt', show_default=True, help='要处理的文件后缀')
def rename(folder, prefix, extension):
    logger.info(f"开始查找文件: 文件夹: {folder}, 前缀: {prefix}, 扩展名: {extension}")

    try:
        config = RenameConfig(
            target_dir=Path(folder),
            prefix=prefix,
            extension=extension
        )
    except ValueError as e:
        logger.error(f"参数错误{e}")
        return

    #校验通过
    do_rename(config)

if __name__ == '__main__':
    cli()