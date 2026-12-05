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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_INPUTMETHOD)

//  QList<QInputMethodQueryEvent::QueryPair>::QList()
extern "C" Q_DECL_EXPORT
QList<QInputMethodQueryEvent::QueryPair> *ritual_list_make_QInputMethodQueryEvent__QueryPair() {
  return new QList<QInputMethodQueryEvent::QueryPair>();
}

//  void QList<QInputMethodQueryEvent::QueryPair>::append(const
//      QInputMethodQueryEvent::QueryPair &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QInputMethodQueryEvent__QueryPair(
    QList<QInputMethodQueryEvent::QueryPair> *self,
    const QInputMethodQueryEvent::QueryPair *element) {
  self->append(*element);
}

//  qsizetype QList<QInputMethodQueryEvent::QueryPair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QInputMethodQueryEvent__QueryPair(
    const QList<QInputMethodQueryEvent::QueryPair> *self) {
  return self->size();
}

//  const QInputMethodQueryEvent::QueryPair
//      &QList<QInputMethodQueryEvent::QueryPair>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QInputMethodQueryEvent::QueryPair *ritual_list_at_QInputMethodQueryEvent__QueryPair(
    const QList<QInputMethodQueryEvent::QueryPair> *self,
    long long index) {
  return new QInputMethodQueryEvent::QueryPair(self->at(index));
}

//  QList<QInputMethodQueryEvent::QueryPair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QInputMethodQueryEvent__QueryPair(
    QList<QInputMethodQueryEvent::QueryPair> *self) {
  delete self;
}

#endif  // !defined(QT_NO_INPUTMETHOD)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_INPUTMETHOD)

//  QInputMethodQueryEvent::QueryPair::~QueryPair()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QInputMethodQueryEvent9QueryPairD1Ev(
    QInputMethodQueryEvent::QueryPair *self) {
  delete self;
}

#endif  // !defined(QT_NO_INPUTMETHOD)
