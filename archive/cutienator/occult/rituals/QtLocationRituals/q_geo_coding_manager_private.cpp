//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeocodingmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocodingmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoCodingManagerPrivate::QGeoCodingManagerPrivate()
extern "C" Q_DECL_EXPORT
QGeoCodingManagerPrivate *ritual_ZN24QGeoCodingManagerPrivateC1Ev() {
  return new QGeoCodingManagerPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCodingManagerPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCodingManagerPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoCodingManagerPrivate>());
}
