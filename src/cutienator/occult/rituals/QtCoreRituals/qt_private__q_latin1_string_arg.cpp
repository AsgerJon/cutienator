//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstring.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstring.h>
#include <QtCore/qlatin1stringview.h>

//  QtPrivate::QLatin1StringArg::QLatin1StringArg()
extern "C" Q_DECL_EXPORT
QtPrivate::QLatin1StringArg *ritual_ZN9QtPrivate16QLatin1StringArgC1Ev() {
  return new QtPrivate::QLatin1StringArg();
}

//  QtPrivate::QLatin1StringArg::QLatin1StringArg(QLatin1StringView v)
extern "C" Q_DECL_EXPORT
QtPrivate::QLatin1StringArg *ritual_ZN9QtPrivate16QLatin1StringArgC1E13QLatin1String(
    const QLatin1String *v) {
  return new QtPrivate::QLatin1StringArg(*v);
}

//  QtPrivate::QLatin1StringArg::~QLatin1StringArg()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QtPrivate16QLatin1StringArgD1Ev(
    QtPrivate::QLatin1StringArg *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtPrivate::QLatin1StringArg::QLatin1StringArg(const
//      QtPrivate::QLatin1StringArg &other)
extern "C" Q_DECL_EXPORT
QtPrivate::QLatin1StringArg *ritual_ZN9QtPrivate16QLatin1StringArgC1ERKS0_(
    const QtPrivate::QLatin1StringArg *other) {
  return new QtPrivate::QLatin1StringArg(*other);
}

//  reads the data member QLatin1StringView
//      QtPrivate::QLatin1StringArg::string
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_get_9QtPrivate16QLatin1StringArg6string(
    QtPrivate::QLatin1StringArg *self) {
  return &self->string;
}

//  writes the data member QLatin1StringView
//      QtPrivate::QLatin1StringArg::string
extern "C" Q_DECL_EXPORT
void ritual_set_9QtPrivate16QLatin1StringArg6string(
    QtPrivate::QLatin1StringArg *self,
    const QLatin1String *value) {
  self->string = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtPrivate::QLatin1StringArg, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtPrivate_QLatin1StringArg() {
  return new QMetaType(QMetaType::fromType<QtPrivate::QLatin1StringArg>());
}
