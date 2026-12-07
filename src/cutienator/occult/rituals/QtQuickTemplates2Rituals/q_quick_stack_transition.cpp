//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickstacktransition_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstacktransition_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstacktransition_p_p.h>
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 11, as local:qquickstacktransition.cpp:exitTransition
static QQuickStackTransition exitTransition(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    QQuickStackTransition st;
    st.status = QQuickStackView::Deactivating;
    st.element = element;

    const QQuickItemViewTransitioner *transitioner = QQuickStackViewPrivate::get(view)->transitioner;

    switch (operation) {
    case QQuickStackView::PushTransition:
        st.type = QQuickItemViewTransitioner::AddTransition;
        if (transitioner)
            st.transition = transitioner->addDisplacedTransition;
        break;
    case QQuickStackView::ReplaceTransition:
        st.type = QQuickItemViewTransitioner::MoveTransition;
        if (transitioner)
            st.transition = transitioner->moveDisplacedTransition;
        break;
    case QQuickStackView::PopTransition:
        st.target = true;
        st.type = QQuickItemViewTransitioner::RemoveTransition;
        st.viewBounds = view->boundingRect();
        if (transitioner)
            st.transition = transitioner->removeTransition;
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    return st;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 81, as local:qquickstacktransition.cpp:operationTransition
static QQuickStackView::Operation operationTransition(QQuickStackView::Operation operation, QQuickStackView::Operation transition)
{
    if (operation == QQuickStackView::Immediate || operation == QQuickStackView::Transition)
        return transition;
    return operation;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 88, as _ZN21QQuickStackTransition7popExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::popExit(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return exitTransition(operationTransition(operation, QQuickStackView::PopTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 45, as local:qquickstacktransition.cpp:enterTransition
static QQuickStackTransition enterTransition(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    QQuickStackTransition st;
    st.status = QQuickStackView::Activating;
    st.element = element;

    const QQuickItemViewTransitioner *transitioner = QQuickStackViewPrivate::get(view)->transitioner;

    switch (operation) {
    case QQuickStackView::PushTransition:
        st.target = true;
        st.type = QQuickItemViewTransitioner::AddTransition;
        st.viewBounds = view->boundingRect();
        if (transitioner)
            st.transition = transitioner->addTransition;
        break;
    case QQuickStackView::ReplaceTransition:
        st.target = true;
        st.type = QQuickItemViewTransitioner::MoveTransition;
        st.viewBounds = view->boundingRect();
        if (transitioner)
            st.transition = transitioner->moveTransition;
        break;
    case QQuickStackView::PopTransition:
        st.type = QQuickItemViewTransitioner::RemoveTransition;
        if (transitioner)
            st.transition = transitioner->removeDisplacedTransition;
        break;
    default:
        Q_UNREACHABLE();
        break;
    }

    return st;
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 93, as _ZN21QQuickStackTransition8popEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::popEnter(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return enterTransition(operationTransition(operation, QQuickStackView::PopTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 98, as _ZN21QQuickStackTransition8pushExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::pushExit(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return exitTransition(operationTransition(operation, QQuickStackView::PushTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 103, as _ZN21QQuickStackTransition9pushEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::pushEnter(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return enterTransition(operationTransition(operation, QQuickStackView::PushTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 108, as _ZN21QQuickStackTransition11replaceExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::replaceExit(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return exitTransition(operationTransition(operation, QQuickStackView::ReplaceTransition), element, view);
}

//  from ../qtdeclarative/src/quicktemplates/qquickstacktransition.cpp, line 113, as _ZN21QQuickStackTransition12replaceEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_
inline QQuickStackTransition QQuickStackTransition::replaceEnter(QQuickStackView::Operation operation, QQuickStackElement *element, QQuickStackView *view)
{
    return enterTransition(operationTransition(operation, QQuickStackView::ReplaceTransition), element, view);
}
//  -----------------------------------------------------------------------

//  QQuickStackTransition
//      QQuickStackTransition::popExit(QQuickStackView::Operation operation,
//      QQuickStackElement *element, QQuickStackView *view)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransition7popExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_(
    QQuickStackView::Operation operation,
    QQuickStackElement *element,
    QQuickStackView *view) {
  return new QQuickStackTransition(
      QQuickStackTransition::popExit(
          operation,
          element,
          view));
}

//  QQuickStackTransition::~QQuickStackTransition()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickStackTransitionD1Ev(QQuickStackTransition *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)
#include <QtCore/qrect.h>

//  QQuickStackTransition::QQuickStackTransition()
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransitionC1Ev() {
  return new QQuickStackTransition();
}

//  QQuickStackTransition::QQuickStackTransition(const QQuickStackTransition
//      &other)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransitionC1ERKS_(
    const QQuickStackTransition *other) {
  return new QQuickStackTransition(*other);
}

//  reads the data member bool QQuickStackTransition::target
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickStackTransition6target(QQuickStackTransition *self) {
  return self->target;
}

//  writes the data member bool QQuickStackTransition::target
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickStackTransition6target(
    QQuickStackTransition *self,
    bool value) {
  self->target = value;
}

//  reads the data member QQuickStackView::Status
//      QQuickStackTransition::status
extern "C" Q_DECL_EXPORT
QQuickStackView::Status ritual_get_21QQuickStackTransition6status(
    QQuickStackTransition *self) {
  return self->status;
}

//  writes the data member QQuickStackView::Status
//      QQuickStackTransition::status
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickStackTransition6status(
    QQuickStackTransition *self,
    QQuickStackView::Status value) {
  self->status = value;
}

//  reads the data member QQuickItemViewTransitioner::TransitionType
//      QQuickStackTransition::type
extern "C" Q_DECL_EXPORT
QQuickItemViewTransitioner::TransitionType ritual_get_21QQuickStackTransition4type(
    QQuickStackTransition *self) {
  return self->type;
}

//  writes the data member QQuickItemViewTransitioner::TransitionType
//      QQuickStackTransition::type
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickStackTransition4type(
    QQuickStackTransition *self,
    QQuickItemViewTransitioner::TransitionType value) {
  self->type = value;
}

//  reads the data member QRectF QQuickStackTransition::viewBounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_21QQuickStackTransition10viewBounds(
    QQuickStackTransition *self) {
  return &self->viewBounds;
}

//  writes the data member QRectF QQuickStackTransition::viewBounds
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickStackTransition10viewBounds(
    QQuickStackTransition *self,
    const QRectF *value) {
  self->viewBounds = *value;
}

//  reads the data member QQuickStackElement * QQuickStackTransition::element
extern "C" Q_DECL_EXPORT
QQuickStackElement *ritual_get_21QQuickStackTransition7element(
    QQuickStackTransition *self) {
  return self->element;
}

//  writes the data member QQuickStackElement *
//      QQuickStackTransition::element
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickStackTransition7element(
    QQuickStackTransition *self,
    QQuickStackElement *value) {
  self->element = value;
}

//  reads the data member QQuickTransition *
//      QQuickStackTransition::transition
extern "C" Q_DECL_EXPORT
QQuickTransition *ritual_get_21QQuickStackTransition10transition(
    QQuickStackTransition *self) {
  return self->transition;
}

//  writes the data member QQuickTransition *
//      QQuickStackTransition::transition
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickStackTransition10transition(
    QQuickStackTransition *self,
    QQuickTransition *value) {
  self->transition = value;
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)

//  QQuickStackTransition
//      QQuickStackTransition::popEnter(QQuickStackView::Operation operation,
//      QQuickStackElement *element, QQuickStackView *view)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransition8popEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_(
    QQuickStackView::Operation operation,
    QQuickStackElement *element,
    QQuickStackView *view) {
  return new QQuickStackTransition(
      QQuickStackTransition::popEnter(
          operation,
          element,
          view));
}

//  QQuickStackTransition
//      QQuickStackTransition::pushExit(QQuickStackView::Operation operation,
//      QQuickStackElement *element, QQuickStackView *view)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransition8pushExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_(
    QQuickStackView::Operation operation,
    QQuickStackElement *element,
    QQuickStackView *view) {
  return new QQuickStackTransition(
      QQuickStackTransition::pushExit(
          operation,
          element,
          view));
}

//  QQuickStackTransition
//      QQuickStackTransition::pushEnter(QQuickStackView::Operation
//      operation, QQuickStackElement *element, QQuickStackView *view)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransition9pushEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_(
    QQuickStackView::Operation operation,
    QQuickStackElement *element,
    QQuickStackView *view) {
  return new QQuickStackTransition(
      QQuickStackTransition::pushEnter(
          operation,
          element,
          view));
}

//  QQuickStackTransition
//      QQuickStackTransition::replaceExit(QQuickStackView::Operation
//      operation, QQuickStackElement *element, QQuickStackView *view)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransition11replaceExitEN15QQuickStackView9OperationEP18QQuickStackElementPS0_(
    QQuickStackView::Operation operation,
    QQuickStackElement *element,
    QQuickStackView *view) {
  return new QQuickStackTransition(
      QQuickStackTransition::replaceExit(
          operation,
          element,
          view));
}

//  QQuickStackTransition
//      QQuickStackTransition::replaceEnter(QQuickStackView::Operation
//      operation, QQuickStackElement *element, QQuickStackView *view)
extern "C" Q_DECL_EXPORT
QQuickStackTransition *ritual_ZN21QQuickStackTransition12replaceEnterEN15QQuickStackView9OperationEP18QQuickStackElementPS0_(
    QQuickStackView::Operation operation,
    QQuickStackElement *element,
    QQuickStackView *view) {
  return new QQuickStackTransition(
      QQuickStackTransition::replaceEnter(
          operation,
          element,
          view));
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_viewtransitions)
#if QT_CONFIG(quick_viewtransitions)

//  the QMetaType of QQuickStackTransition, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStackTransition() {
  return new QMetaType(QMetaType::fromType<QQuickStackTransition>());
}

#endif  // QT_CONFIG(quick_viewtransitions)
#endif  // QT_CONFIG(quick_viewtransitions)
