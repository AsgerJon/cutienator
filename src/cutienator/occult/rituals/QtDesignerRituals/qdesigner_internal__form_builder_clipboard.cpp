//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qsimpleresource_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qsimpleresource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard()
extern "C" Q_DECL_EXPORT
qdesigner_internal::FormBuilderClipboard *ritual_ZN18qdesigner_internal20FormBuilderClipboardC1Ev() {
  return new qdesigner_internal::FormBuilderClipboard();
}

//  qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard(QWidget
//      *w)
extern "C" Q_DECL_EXPORT
qdesigner_internal::FormBuilderClipboard *ritual_ZN18qdesigner_internal20FormBuilderClipboardC1EP7QWidget(
    QWidget *w) {
  return new qdesigner_internal::FormBuilderClipboard(w);
}

//  bool qdesigner_internal::FormBuilderClipboard::empty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal20FormBuilderClipboard5emptyEv(
    const qdesigner_internal::FormBuilderClipboard *self) {
  return self->empty();
}

//  qdesigner_internal::FormBuilderClipboard::~FormBuilderClipboard()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal20FormBuilderClipboardD1Ev(
    qdesigner_internal::FormBuilderClipboard *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtWidgets/qwidget.h>
#include <QtGui/qaction.h>
#include <QtCore/qlist.h>

//  qdesigner_internal::FormBuilderClipboard::FormBuilderClipboard(const
//      qdesigner_internal::FormBuilderClipboard &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::FormBuilderClipboard *ritual_ZN18qdesigner_internal20FormBuilderClipboardC1ERKS0_(
    const qdesigner_internal::FormBuilderClipboard *other) {
  return new qdesigner_internal::FormBuilderClipboard(*other);
}

//  reads the data member QWidgetList
//      qdesigner_internal::FormBuilderClipboard::m_widgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal20FormBuilderClipboard9m_widgets(
    qdesigner_internal::FormBuilderClipboard *self) {
  return &self->m_widgets;
}

//  writes the data member QWidgetList
//      qdesigner_internal::FormBuilderClipboard::m_widgets
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20FormBuilderClipboard9m_widgets(
    qdesigner_internal::FormBuilderClipboard *self,
    const QList<QWidget *> *value) {
  self->m_widgets = *value;
}

//  reads the data member ActionList
//      qdesigner_internal::FormBuilderClipboard::m_actions
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_get_18qdesigner_internal20FormBuilderClipboard9m_actions(
    qdesigner_internal::FormBuilderClipboard *self) {
  return &self->m_actions;
}

//  writes the data member ActionList
//      qdesigner_internal::FormBuilderClipboard::m_actions
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal20FormBuilderClipboard9m_actions(
    qdesigner_internal::FormBuilderClipboard *self,
    const QList<QAction *> *value) {
  self->m_actions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::FormBuilderClipboard, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_FormBuilderClipboard() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::FormBuilderClipboard>());
}
