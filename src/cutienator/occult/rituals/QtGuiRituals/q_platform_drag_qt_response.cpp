//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformdrag.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qplatformdrag.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QPlatformDragQtResponse::QPlatformDragQtResponse(bool accepted,
//      Qt::DropAction acceptedAction, QRect answerRect)
extern "C" Q_DECL_EXPORT
QPlatformDragQtResponse *ritual_ZN23QPlatformDragQtResponseC1EbN2Qt10DropActionE5QRect(
    bool accepted,
    Qt::DropAction acceptedAction,
    const QRect *answerRect) {
  return new QPlatformDragQtResponse(accepted, acceptedAction, *answerRect);
}

//  QRect QPlatformDragQtResponse::answerRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK23QPlatformDragQtResponse10answerRectEv(
    const QPlatformDragQtResponse *self) {
  return new QRect(self->answerRect());
}

//  QPlatformDragQtResponse::~QPlatformDragQtResponse()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformDragQtResponseD1Ev(QPlatformDragQtResponse *self) {
  delete self;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  QPlatformDragQtResponse::QPlatformDragQtResponse(const
//      QPlatformDragQtResponse &other)
extern "C" Q_DECL_EXPORT
QPlatformDragQtResponse *ritual_ZN23QPlatformDragQtResponseC1ERKS_(
    const QPlatformDragQtResponse *other) {
  return new QPlatformDragQtResponse(*other);
}

//  reads the data member QRect QPlatformDragQtResponse::m_answer_rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_23QPlatformDragQtResponse13m_answer_rect(
    QPlatformDragQtResponse *self) {
  return &self->m_answer_rect;
}

//  writes the data member QRect QPlatformDragQtResponse::m_answer_rect
extern "C" Q_DECL_EXPORT
void ritual_set_23QPlatformDragQtResponse13m_answer_rect(
    QPlatformDragQtResponse *self,
    const QRect *value) {
  self->m_answer_rect = *value;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)
