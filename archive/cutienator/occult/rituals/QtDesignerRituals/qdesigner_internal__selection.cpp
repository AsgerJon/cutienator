//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_objectinspector_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_objectinspector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  bool qdesigner_internal::Selection::empty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal9Selection5emptyEv(
    const qdesigner_internal::Selection *self) {
  return self->empty();
}

//  void qdesigner_internal::Selection::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal9Selection5clearEv(
    qdesigner_internal::Selection *self) {
  self->clear();
}

//  QObjectList qdesigner_internal::Selection::selection() const
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZNK18qdesigner_internal9Selection9selectionEv(
    const qdesigner_internal::Selection *self) {
  return new QList<QObject *>(self->selection());
}

//  qdesigner_internal::Selection::~Selection()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal9SelectionD1Ev(
    qdesigner_internal::Selection *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtWidgets/qwidget.h>

//  qdesigner_internal::Selection::Selection()
extern "C" Q_DECL_EXPORT
qdesigner_internal::Selection *ritual_ZN18qdesigner_internal9SelectionC1Ev() {
  return new qdesigner_internal::Selection();
}

//  qdesigner_internal::Selection::Selection(const
//      qdesigner_internal::Selection &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Selection *ritual_ZN18qdesigner_internal9SelectionC1ERKS0_(
    const qdesigner_internal::Selection *other) {
  return new qdesigner_internal::Selection(*other);
}

//  reads the data member QWidgetList qdesigner_internal::Selection::managed
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal9Selection7managed(
    qdesigner_internal::Selection *self) {
  return &self->managed;
}

//  writes the data member QWidgetList qdesigner_internal::Selection::managed
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal9Selection7managed(
    qdesigner_internal::Selection *self,
    const QList<QWidget *> *value) {
  self->managed = *value;
}

//  reads the data member QWidgetList
//      qdesigner_internal::Selection::unmanaged
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal9Selection9unmanaged(
    qdesigner_internal::Selection *self) {
  return &self->unmanaged;
}

//  writes the data member QWidgetList
//      qdesigner_internal::Selection::unmanaged
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal9Selection9unmanaged(
    qdesigner_internal::Selection *self,
    const QList<QWidget *> *value) {
  self->unmanaged = *value;
}

//  reads the data member QObjectList qdesigner_internal::Selection::objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_18qdesigner_internal9Selection7objects(
    qdesigner_internal::Selection *self) {
  return &self->objects;
}

//  writes the data member QObjectList qdesigner_internal::Selection::objects
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal9Selection7objects(
    qdesigner_internal::Selection *self,
    const QList<QObject *> *value) {
  self->objects = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::Selection, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_Selection() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::Selection>());
}
