//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsresourcefilemapper_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsresourcefilemapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSResourceFileMapper::Filter::~Filter()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQmlJSResourceFileMapper6FilterD1Ev(
    QQmlJSResourceFileMapper::Filter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlJSResourceFileMapper::Filter::Filter()
extern "C" Q_DECL_EXPORT
QQmlJSResourceFileMapper::Filter *ritual_ZN24QQmlJSResourceFileMapper6FilterC1Ev() {
  return new QQmlJSResourceFileMapper::Filter();
}

//  QQmlJSResourceFileMapper::Filter::Filter(const
//      QQmlJSResourceFileMapper::Filter &other)
extern "C" Q_DECL_EXPORT
QQmlJSResourceFileMapper::Filter *ritual_ZN24QQmlJSResourceFileMapper6FilterC1ERKS0_(
    const QQmlJSResourceFileMapper::Filter *other) {
  return new QQmlJSResourceFileMapper::Filter(*other);
}

//  reads the data member QString QQmlJSResourceFileMapper::Filter::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQmlJSResourceFileMapper6Filter4path(
    QQmlJSResourceFileMapper::Filter *self) {
  return new QString(self->path);
}

//  writes the data member QString QQmlJSResourceFileMapper::Filter::path
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJSResourceFileMapper6Filter4path(
    QQmlJSResourceFileMapper::Filter *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QStringList
//      QQmlJSResourceFileMapper::Filter::suffixes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_24QQmlJSResourceFileMapper6Filter8suffixes(
    QQmlJSResourceFileMapper::Filter *self) {
  return &self->suffixes;
}

//  writes the data member QStringList
//      QQmlJSResourceFileMapper::Filter::suffixes
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJSResourceFileMapper6Filter8suffixes(
    QQmlJSResourceFileMapper::Filter *self,
    const QList<QString> *value) {
  self->suffixes = *value;
}

//  reads the data member FilterFlags QQmlJSResourceFileMapper::Filter::flags
extern "C" Q_DECL_EXPORT
int ritual_get_24QQmlJSResourceFileMapper6Filter5flags(
    QQmlJSResourceFileMapper::Filter *self) {
  return static_cast<int>(self->flags.toInt());
}

//  writes the data member FilterFlags
//      QQmlJSResourceFileMapper::Filter::flags
extern "C" Q_DECL_EXPORT
void ritual_set_24QQmlJSResourceFileMapper6Filter5flags(
    QQmlJSResourceFileMapper::Filter *self,
    int value) {
  self->flags = QFlags<QQmlJSResourceFileMapper::FilterMode>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSResourceFileMapper::Filter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSResourceFileMapper_Filter() {
  return new QMetaType(QMetaType::fromType<QQmlJSResourceFileMapper::Filter>());
}
