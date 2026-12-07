//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qabstractfileengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qabstractfileengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractFileEngine::MapExtensionOption::MapExtensionOption(qint64 off,
//      qint64 sz, QFile::MemoryMapFlags f)
extern "C" Q_DECL_EXPORT
QAbstractFileEngine::MapExtensionOption *ritual_ZN19QAbstractFileEngine18MapExtensionOptionC1Exx6QFlagsIN11QFileDevice13MemoryMapFlagEE(
    qint64 off,
    qint64 sz,
    int f) {
  return new QAbstractFileEngine::MapExtensionOption(
      off,
      sz,
      QFlags<QFileDevice::MemoryMapFlag>::fromInt(f));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qint64
//      QAbstractFileEngine::MapExtensionOption::offset
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QAbstractFileEngine18MapExtensionOption6offset(
    QAbstractFileEngine::MapExtensionOption *self) {
  return self->offset;
}

//  writes the data member qint64
//      QAbstractFileEngine::MapExtensionOption::offset
extern "C" Q_DECL_EXPORT
void ritual_set_19QAbstractFileEngine18MapExtensionOption6offset(
    QAbstractFileEngine::MapExtensionOption *self,
    qint64 value) {
  self->offset = value;
}

//  reads the data member qint64
//      QAbstractFileEngine::MapExtensionOption::size
extern "C" Q_DECL_EXPORT
qint64 ritual_get_19QAbstractFileEngine18MapExtensionOption4size(
    QAbstractFileEngine::MapExtensionOption *self) {
  return self->size;
}

//  writes the data member qint64
//      QAbstractFileEngine::MapExtensionOption::size
extern "C" Q_DECL_EXPORT
void ritual_set_19QAbstractFileEngine18MapExtensionOption4size(
    QAbstractFileEngine::MapExtensionOption *self,
    qint64 value) {
  self->size = value;
}

//  reads the data member QFile::MemoryMapFlags
//      QAbstractFileEngine::MapExtensionOption::flags
extern "C" Q_DECL_EXPORT
int ritual_get_19QAbstractFileEngine18MapExtensionOption5flags(
    QAbstractFileEngine::MapExtensionOption *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member QFile::MemoryMapFlags
//      QAbstractFileEngine::MapExtensionOption::flags
extern "C" Q_DECL_EXPORT
void ritual_set_19QAbstractFileEngine18MapExtensionOption5flags(
    QAbstractFileEngine::MapExtensionOption *self,
    int value) {
  self->flags = QFlags<QFileDevice::MemoryMapFlag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractFileEngine::MapExtensionOption, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractFileEngine_MapExtensionOption() {
  return new QMetaType(QMetaType::fromType<QAbstractFileEngine::MapExtensionOption>());
}
