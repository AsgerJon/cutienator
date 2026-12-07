//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformdrag.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformdrag.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlatformDropQtResponse::QPlatformDropQtResponse(bool accepted,
//      Qt::DropAction acceptedAction)
extern "C" Q_DECL_EXPORT
QPlatformDropQtResponse *ritual_ZN23QPlatformDropQtResponseC1EbN2Qt10DropActionE(
    bool accepted,
    Qt::DropAction acceptedAction) {
  return new QPlatformDropQtResponse(accepted, acceptedAction);
}

//  bool QPlatformDropQtResponse::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QPlatformDropQtResponse10isAcceptedEv(
    const QPlatformDropQtResponse *self) {
  return self->isAccepted();
}

//  Qt::DropAction QPlatformDropQtResponse::acceptedAction() const
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_ZNK23QPlatformDropQtResponse14acceptedActionEv(
    const QPlatformDropQtResponse *self) {
  return self->acceptedAction();
}

//  QPlatformDropQtResponse::~QPlatformDropQtResponse()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformDropQtResponseD1Ev(QPlatformDropQtResponse *self) {
  delete self;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  QPlatformDropQtResponse::QPlatformDropQtResponse(const
//      QPlatformDropQtResponse &other)
extern "C" Q_DECL_EXPORT
QPlatformDropQtResponse *ritual_ZN23QPlatformDropQtResponseC1ERKS_(
    const QPlatformDropQtResponse *other) {
  return new QPlatformDropQtResponse(*other);
}

//  reads the data member bool QPlatformDropQtResponse::m_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_23QPlatformDropQtResponse10m_accepted(
    QPlatformDropQtResponse *self) {
  return self->m_accepted;
}

//  writes the data member bool QPlatformDropQtResponse::m_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_23QPlatformDropQtResponse10m_accepted(
    QPlatformDropQtResponse *self,
    bool value) {
  self->m_accepted = value;
}

//  reads the data member Qt::DropAction
//      QPlatformDropQtResponse::m_accepted_action
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_get_23QPlatformDropQtResponse17m_accepted_action(
    QPlatformDropQtResponse *self) {
  return self->m_accepted_action;
}

//  writes the data member Qt::DropAction
//      QPlatformDropQtResponse::m_accepted_action
extern "C" Q_DECL_EXPORT
void ritual_set_23QPlatformDropQtResponse17m_accepted_action(
    QPlatformDropQtResponse *self,
    Qt::DropAction value) {
  self->m_accepted_action = value;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  the QMetaType of QPlatformDropQtResponse, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformDropQtResponse() {
  return new QMetaType(QMetaType::fromType<QPlatformDropQtResponse>());
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)
