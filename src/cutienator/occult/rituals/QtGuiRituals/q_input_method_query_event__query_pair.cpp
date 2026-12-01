//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_INPUTMETHOD)
#include <QtGui/qevent.h>
#include <QtCore/qvariant.h>

//  QInputMethodQueryEvent::QueryPair::QueryPair()
extern "C" Q_DECL_EXPORT
QInputMethodQueryEvent::QueryPair *ritual_ZN22QInputMethodQueryEvent9QueryPairC1Ev() {
  return new QInputMethodQueryEvent::QueryPair();
}

//  reads the data member Qt::InputMethodQuery
//      QInputMethodQueryEvent::QueryPair::query
extern "C" Q_DECL_EXPORT
Qt::InputMethodQuery ritual_get_22QInputMethodQueryEvent9QueryPair5query(
    QInputMethodQueryEvent::QueryPair *self) {
  return self->query;
}

//  writes the data member Qt::InputMethodQuery
//      QInputMethodQueryEvent::QueryPair::query
extern "C" Q_DECL_EXPORT
void ritual_set_22QInputMethodQueryEvent9QueryPair5query(
    QInputMethodQueryEvent::QueryPair *self,
    Qt::InputMethodQuery value) {
  self->query = value;
}

//  reads the data member QVariant QInputMethodQueryEvent::QueryPair::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QInputMethodQueryEvent9QueryPair5value(
    QInputMethodQueryEvent::QueryPair *self) {
  return &self->value;
}

//  writes the data member QVariant QInputMethodQueryEvent::QueryPair::value
extern "C" Q_DECL_EXPORT
void ritual_set_22QInputMethodQueryEvent9QueryPair5value(
    QInputMethodQueryEvent::QueryPair *self,
    const QVariant *value) {
  self->value = *value;
}

#endif  // !defined(QT_NO_INPUTMETHOD)
