//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qlayout_widget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qlayout_widget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::LayoutProperties::LayoutProperties()
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutProperties *ritual_ZN18qdesigner_internal16LayoutPropertiesC1Ev() {
  return new qdesigner_internal::LayoutProperties();
}

//  void qdesigner_internal::LayoutProperties::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16LayoutProperties5clearEv(
    qdesigner_internal::LayoutProperties *self) {
  self->clear();
}

//  int qdesigner_internal::LayoutProperties::visibleProperties(const QLayout
//      *layout)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal16LayoutProperties17visiblePropertiesEPK7QLayout(
    const QLayout *layout) {
  return qdesigner_internal::LayoutProperties::visibleProperties(layout);
}

//  int qdesigner_internal::LayoutProperties::fromPropertySheet(const
//      QDesignerFormEditorInterface *core, QLayout *l, int mask)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal16LayoutProperties17fromPropertySheetEPK28QDesignerFormEditorInterfaceP7QLayouti(
    qdesigner_internal::LayoutProperties *self,
    const QDesignerFormEditorInterface *core,
    QLayout *l,
    int mask) {
  return self->fromPropertySheet(core, l, mask);
}

//  int qdesigner_internal::LayoutProperties::toPropertySheet(const
//      QDesignerFormEditorInterface *core, QLayout *l, int mask, bool
//      applyChanged) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal16LayoutProperties15toPropertySheetEPK28QDesignerFormEditorInterfaceP7QLayoutib(
    const qdesigner_internal::LayoutProperties *self,
    const QDesignerFormEditorInterface *core,
    QLayout *l,
    int mask,
    bool applyChanged) {
  return self->toPropertySheet(core, l, mask, applyChanged);
}

//  qdesigner_internal::LayoutProperties::~LayoutProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal16LayoutPropertiesD1Ev(
    qdesigner_internal::LayoutProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  qdesigner_internal::LayoutProperties::LayoutProperties(const
//      qdesigner_internal::LayoutProperties &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutProperties *ritual_ZN18qdesigner_internal16LayoutPropertiesC1ERKS0_(
    const qdesigner_internal::LayoutProperties *other) {
  return new qdesigner_internal::LayoutProperties(*other);
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_objectName
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties12m_objectName(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_objectName;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_objectName
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties12m_objectName(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_objectName = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_objectNameChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties19m_objectNameChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_objectNameChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_objectNameChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties19m_objectNameChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_objectNameChanged = value;
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_sizeConstraint
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties16m_sizeConstraint(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_sizeConstraint;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_sizeConstraint
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties16m_sizeConstraint(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_sizeConstraint = *value;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_sizeConstraintChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties23m_sizeConstraintChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_sizeConstraintChanged;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_sizeConstraintChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties23m_sizeConstraintChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_sizeConstraintChanged = value;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicyChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties26m_fieldGrowthPolicyChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_fieldGrowthPolicyChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicyChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties26m_fieldGrowthPolicyChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_fieldGrowthPolicyChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicy
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties19m_fieldGrowthPolicy(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_fieldGrowthPolicy;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_fieldGrowthPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties19m_fieldGrowthPolicy(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_fieldGrowthPolicy = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_rowWrapPolicyChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties22m_rowWrapPolicyChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_rowWrapPolicyChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_rowWrapPolicyChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties22m_rowWrapPolicyChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_rowWrapPolicyChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_rowWrapPolicy
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties15m_rowWrapPolicy(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_rowWrapPolicy;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_rowWrapPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties15m_rowWrapPolicy(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_rowWrapPolicy = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_labelAlignmentChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties23m_labelAlignmentChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_labelAlignmentChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_labelAlignmentChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties23m_labelAlignmentChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_labelAlignmentChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_labelAlignment
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties16m_labelAlignment(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_labelAlignment;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_labelAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties16m_labelAlignment(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_labelAlignment = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_formAlignmentChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties22m_formAlignmentChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_formAlignmentChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_formAlignmentChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties22m_formAlignmentChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_formAlignmentChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_formAlignment
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties15m_formAlignment(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_formAlignment;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_formAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties15m_formAlignment(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_formAlignment = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_boxStretchChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties19m_boxStretchChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_boxStretchChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_boxStretchChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties19m_boxStretchChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_boxStretchChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_boxStretch
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties12m_boxStretch(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_boxStretch;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_boxStretch
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties12m_boxStretch(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_boxStretch = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_gridRowStretchChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties23m_gridRowStretchChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_gridRowStretchChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_gridRowStretchChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties23m_gridRowStretchChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_gridRowStretchChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridRowStretch
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties16m_gridRowStretch(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_gridRowStretch;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridRowStretch
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties16m_gridRowStretch(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_gridRowStretch = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_gridColumnStretchChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties26m_gridColumnStretchChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_gridColumnStretchChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_gridColumnStretchChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties26m_gridColumnStretchChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_gridColumnStretchChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridColumnStretch
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties19m_gridColumnStretch(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_gridColumnStretch;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridColumnStretch
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties19m_gridColumnStretch(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_gridColumnStretch = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_gridRowMinimumHeightChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties29m_gridRowMinimumHeightChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_gridRowMinimumHeightChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_gridRowMinimumHeightChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties29m_gridRowMinimumHeightChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_gridRowMinimumHeightChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridRowMinimumHeight
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties22m_gridRowMinimumHeight(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_gridRowMinimumHeight;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridRowMinimumHeight
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties22m_gridRowMinimumHeight(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_gridRowMinimumHeight = *value;
}

//  reads the data member bool
//      qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidthChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal16LayoutProperties31m_gridColumnMinimumWidthChanged(
    qdesigner_internal::LayoutProperties *self) {
  return self->m_gridColumnMinimumWidthChanged;
}

//  writes the data member bool
//      qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidthChanged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties31m_gridColumnMinimumWidthChanged(
    qdesigner_internal::LayoutProperties *self,
    bool value) {
  self->m_gridColumnMinimumWidthChanged = value;
}

//  reads the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidth
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_18qdesigner_internal16LayoutProperties24m_gridColumnMinimumWidth(
    qdesigner_internal::LayoutProperties *self) {
  return &self->m_gridColumnMinimumWidth;
}

//  writes the data member QVariant
//      qdesigner_internal::LayoutProperties::m_gridColumnMinimumWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal16LayoutProperties24m_gridColumnMinimumWidth(
    qdesigner_internal::LayoutProperties *self,
    const QVariant *value) {
  self->m_gridColumnMinimumWidth = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::LayoutProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_LayoutProperties() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::LayoutProperties>());
}
