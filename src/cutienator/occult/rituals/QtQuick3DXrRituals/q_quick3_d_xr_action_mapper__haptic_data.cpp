//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxractionmapper_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DXr/private/qtquick3dxrglobal_p.h>
#include <QtQuick3DXr/QtQuick3DXr>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DXr/private/qquick3dxractionmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuick3DXrActionMapper::HapticData::HapticData()
extern "C" Q_DECL_EXPORT
QQuick3DXrActionMapper::HapticData *ritual_ZN22QQuick3DXrActionMapper10HapticDataC1Ev() {
  return new QQuick3DXrActionMapper::HapticData();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuick3DXrActionMapper::HapticData::~HapticData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuick3DXrActionMapper10HapticDataD1Ev(
    QQuick3DXrActionMapper::HapticData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DXrActionMapper::HapticData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DXrActionMapper_HapticData() {
  return new QMetaType(QMetaType::fromType<QQuick3DXrActionMapper::HapticData>());
}
