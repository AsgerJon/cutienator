//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_widgetitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_widgetitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::QDesignerWidgetItemInstaller::QDesignerWidgetItemInst
//      aller()
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerWidgetItemInstaller *ritual_ZN18qdesigner_internal28QDesignerWidgetItemInstallerC1Ev() {
  return new qdesigner_internal::QDesignerWidgetItemInstaller();
}

//  qdesigner_internal::QDesignerWidgetItemInstaller::~QDesignerWidgetItemIns
//      taller()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal28QDesignerWidgetItemInstallerD1Ev(
    qdesigner_internal::QDesignerWidgetItemInstaller *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::QDesignerWidgetItemInstaller, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_QDesignerWidgetItemInstaller() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::QDesignerWidgetItemInstaller>());
}
