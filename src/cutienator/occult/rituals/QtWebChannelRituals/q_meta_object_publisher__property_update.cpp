//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtWebChannel/QtWebChannel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/private/qmetaobjectpublisher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QSet>

//  QSet<int> QMetaObjectPublisher::PropertyUpdate::propertyIndices(const
//      SignalToPropertyNameMap &map) const
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_ZNK20QMetaObjectPublisher14PropertyUpdate15propertyIndicesERK5QHashIi4QSetIiEE(
    const QMetaObjectPublisher::PropertyUpdate *self,
    const QMetaObjectPublisher::SignalToPropertyNameMap *map) {
  return new QSet<int>(self->propertyIndices(*map));
}

//  QMetaObjectPublisher::PropertyUpdate::PropertyUpdate()
extern "C" Q_DECL_EXPORT
QMetaObjectPublisher::PropertyUpdate *ritual_ZN20QMetaObjectPublisher14PropertyUpdateC1Ev() {
  return new QMetaObjectPublisher::PropertyUpdate();
}

//  a QSet<int> a ritual of QMetaObjectPublisher::PropertyUpdate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMetaObjectPublisher_PropertyUpdate__QSet_int(
    QSet<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QMetaObjectPublisher::PropertyUpdate::~PropertyUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMetaObjectPublisher14PropertyUpdateD1Ev(
    QMetaObjectPublisher::PropertyUpdate *self) {
  delete self;
}

//  reads the data member QSet<int>
//      QMetaObjectPublisher::PropertyUpdate::plainProperties
extern "C" Q_DECL_EXPORT
QSet<int> *ritual_get_20QMetaObjectPublisher14PropertyUpdate15plainProperties(
    QMetaObjectPublisher::PropertyUpdate *self) {
  return &self->plainProperties;
}

//  writes the data member QSet<int>
//      QMetaObjectPublisher::PropertyUpdate::plainProperties
extern "C" Q_DECL_EXPORT
void ritual_set_20QMetaObjectPublisher14PropertyUpdate15plainProperties(
    QMetaObjectPublisher::PropertyUpdate *self,
    const QSet<int> *value) {
  self->plainProperties = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMetaObjectPublisher::PropertyUpdate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaObjectPublisher_PropertyUpdate() {
  return new QMetaType(QMetaType::fromType<QMetaObjectPublisher::PropertyUpdate>());
}
