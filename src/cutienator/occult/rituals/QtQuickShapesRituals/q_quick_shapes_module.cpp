//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQuickShapesModule::defineModule()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickShapesModule12defineModuleEv() {
  QQuickShapesModule::defineModule();
}

//  QQuickShapesModule::~QQuickShapesModule()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickShapesModuleD1Ev(QQuickShapesModule *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickShapesModule::QQuickShapesModule()
extern "C" Q_DECL_EXPORT
QQuickShapesModule *ritual_ZN18QQuickShapesModuleC1Ev() {
  return new QQuickShapesModule();
}

//  QQuickShapesModule::QQuickShapesModule(const QQuickShapesModule &other)
extern "C" Q_DECL_EXPORT
QQuickShapesModule *ritual_ZN18QQuickShapesModuleC1ERKS_(
    const QQuickShapesModule *other) {
  return new QQuickShapesModule(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickShapesModule, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickShapesModule() {
  return new QMetaType(QMetaType::fromType<QQuickShapesModule>());
}
