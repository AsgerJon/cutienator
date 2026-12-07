//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qversiontagging.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(version_tagging)
#if !defined(QVERSIONTAGGING_H)
#include <QtCore/qglobal.h>

//  QtPrivate::QVersionTag::QVersionTag(const void *sym, int currentVersion)
extern "C" Q_DECL_EXPORT
QtPrivate::QVersionTag *ritual_ZN9QtPrivate11QVersionTagC1EPKvi(
    const void *sym,
    int currentVersion) {
  return new QtPrivate::QVersionTag(sym, currentVersion);
}

//  QtPrivate::QVersionTag::~QVersionTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate11QVersionTagD1Ev(QtPrivate::QVersionTag *self) {
  delete self;
}

#endif  // !defined(QVERSIONTAGGING_H)
#endif  // QT_CONFIG(version_tagging)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(version_tagging)
#if !defined(QVERSIONTAGGING_H)

//  QtPrivate::QVersionTag::QVersionTag(const QtPrivate::QVersionTag &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QVersionTag *ritual_ZN9QtPrivate11QVersionTagC1ERKS0_(
    const QtPrivate::QVersionTag *other) {
  return new QtPrivate::QVersionTag(*other);
}

//  reads the data member const void * QtPrivate::QVersionTag::symbol
extern "C" Q_DECL_EXPORT
const void *ritual_get_9QtPrivate11QVersionTag6symbol(
    QtPrivate::QVersionTag *self) {
  return self->symbol;
}

//  writes the data member const void * QtPrivate::QVersionTag::symbol
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate11QVersionTag6symbol(
    QtPrivate::QVersionTag *self,
    const void *value) {
  self->symbol = value;
}

//  reads the data member quintptr QtPrivate::QVersionTag::version
extern "C" Q_DECL_EXPORT
quintptr ritual_get_9QtPrivate11QVersionTag7version(
    QtPrivate::QVersionTag *self) {
  return self->version;
}

//  writes the data member quintptr QtPrivate::QVersionTag::version
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate11QVersionTag7version(
    QtPrivate::QVersionTag *self,
    quintptr value) {
  self->version = value;
}

#endif  // !defined(QVERSIONTAGGING_H)
#endif  // QT_CONFIG(version_tagging)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(version_tagging)
#if !defined(QVERSIONTAGGING_H)

//  the QMetaType of QtPrivate::QVersionTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QVersionTag() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QVersionTag>());
}

#endif  // !defined(QVERSIONTAGGING_H)
#endif  // QT_CONFIG(version_tagging)
