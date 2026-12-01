//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebChannel/QtWebChannel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebChannel/6.12.0/QtWebChannel/private/qmetaobjectpublisher_p.h>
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
