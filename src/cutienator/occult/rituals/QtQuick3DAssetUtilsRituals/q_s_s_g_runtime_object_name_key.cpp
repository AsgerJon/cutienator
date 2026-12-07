//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DAsset
//  Utils/6.12.0/QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>

//  bool operator==(const QSSGRuntimeObjectNameKey &lhs, const
//      QSSGRuntimeObjectNameKey &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK24QSSGRuntimeObjectNameKeyS1_(
    const QSSGRuntimeObjectNameKey *lhs,
    const QSSGRuntimeObjectNameKey *rhs) {
  return operator==(*lhs, *rhs);
}

//  QSSGRuntimeObjectNameKey::~QSSGRuntimeObjectNameKey()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRuntimeObjectNameKeyD1Ev(
    QSSGRuntimeObjectNameKey *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QSSGRuntimeObjectNameKey::QSSGRuntimeObjectNameKey()
extern "C" Q_DECL_EXPORT
QSSGRuntimeObjectNameKey *ritual_ZN24QSSGRuntimeObjectNameKeyC1Ev() {
  return new QSSGRuntimeObjectNameKey();
}

//  QSSGRuntimeObjectNameKey::QSSGRuntimeObjectNameKey(const
//      QSSGRuntimeObjectNameKey &other)
extern "C" Q_DECL_EXPORT
QSSGRuntimeObjectNameKey *ritual_ZN24QSSGRuntimeObjectNameKeyC1ERKS_(
    const QSSGRuntimeObjectNameKey *other) {
  return new QSSGRuntimeObjectNameKey(*other);
}

//  reads the data member QString QSSGRuntimeObjectNameKey::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QSSGRuntimeObjectNameKey4name(
    QSSGRuntimeObjectNameKey *self) {
  return new QString(self->name);
}

//  writes the data member QString QSSGRuntimeObjectNameKey::name
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRuntimeObjectNameKey4name(
    QSSGRuntimeObjectNameKey *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QSSGRuntimeObjectNameKey::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QSSGRuntimeObjectNameKey4path(
    QSSGRuntimeObjectNameKey *self) {
  return new QString(self->path);
}

//  writes the data member QString QSSGRuntimeObjectNameKey::path
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRuntimeObjectNameKey4path(
    QSSGRuntimeObjectNameKey *self,
    const QString *value) {
  self->path = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRuntimeObjectNameKey, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRuntimeObjectNameKey() {
  return new QMetaType(QMetaType::fromType<QSSGRuntimeObjectNameKey>());
}
