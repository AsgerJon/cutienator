//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::UpdateBlocker::UpdateBlocker(QWidget *w)
extern "C" Q_DECL_EXPORT
qdesigner_internal::UpdateBlocker *ritual_ZN18qdesigner_internal13UpdateBlockerC1EP7QWidget(
    QWidget *w) {
  return new qdesigner_internal::UpdateBlocker(w);
}

//  qdesigner_internal::UpdateBlocker::~UpdateBlocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13UpdateBlockerD1Ev(
    qdesigner_internal::UpdateBlocker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWidget *
//      qdesigner_internal::UpdateBlocker::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal13UpdateBlocker8m_widget(
    qdesigner_internal::UpdateBlocker *self) {
  return self->m_widget;
}

//  writes the data member QWidget *
//      qdesigner_internal::UpdateBlocker::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13UpdateBlocker8m_widget(
    qdesigner_internal::UpdateBlocker *self,
    QWidget *value) {
  self->m_widget = value;
}

//  reads the data member const bool
//      qdesigner_internal::UpdateBlocker::m_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal13UpdateBlocker9m_enabled(
    qdesigner_internal::UpdateBlocker *self) {
  return self->m_enabled;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::UpdateBlocker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_UpdateBlocker() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::UpdateBlocker>());
}
