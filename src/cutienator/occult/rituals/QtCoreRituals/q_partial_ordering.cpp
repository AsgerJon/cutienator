//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_q_partial_ordering_Less,
//  ritual_cute_q_partial_ordering_Equivalent,
//  ritual_cute_q_partial_ordering_Greater,
//  ritual_cute_q_partial_ordering_Unordered,
//  ritual_cute_q_partial_ordering_less,
//  ritual_cute_q_partial_ordering_equivalent,
//  ritual_cute_q_partial_ordering_greater,
//  ritual_cute_q_partial_ordering_unordered, written by hand on 2026-12-08
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qcompare.h>
#include <QtCore/qflags.h>













//  bool operator==(QPartialOrdering lhs, QPartialOrdering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq16QPartialOrderingS_(
    const QPartialOrdering *lhs,
    const QPartialOrdering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(QPartialOrdering lhs, QPartialOrdering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zne16QPartialOrderingS_(
    const QPartialOrdering *lhs,
    const QPartialOrdering *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QPartialOrdering::QPartialOrdering(Qt::partial_ordering order)
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_ZN16QPartialOrderingC1EN2Qt16partial_orderingE(
    const Qt::partial_ordering *order) {
  return new QPartialOrdering(*order);
}

//  QPartialOrdering::QPartialOrdering(Qt::weak_ordering stdorder)
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_ZN16QPartialOrderingC1EN2Qt13weak_orderingE(
    const Qt::weak_ordering *stdorder) {
  return new QPartialOrdering(*stdorder);
}

//  QPartialOrdering::QPartialOrdering(Qt::strong_ordering stdorder)
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_ZN16QPartialOrderingC1EN2Qt15strong_orderingE(
    const Qt::strong_ordering *stdorder) {
  return new QPartialOrdering(*stdorder);
}

//  Qt::partial_ordering QPartialOrdering::operator partial_ordering() const
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_ZNK16QPartialOrderingcvN2Qt16partial_orderingEEv(
    const QPartialOrdering *self) {
  return new Qt::partial_ordering(self->operator Qt::partial_ordering());
}

//  bool operator==(QPartialOrdering lhs, Qt::partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq16QPartialOrderingN2Qt16partial_orderingE(
    const QPartialOrdering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(QPartialOrdering lhs, Qt::partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zne16QPartialOrderingN2Qt16partial_orderingE(
    const QPartialOrdering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(Qt::partial_ordering lhs, QPartialOrdering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN2Qt16partial_orderingE16QPartialOrdering(
    const Qt::partial_ordering *lhs,
    const QPartialOrdering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(Qt::partial_ordering lhs, QPartialOrdering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN2Qt16partial_orderingE16QPartialOrdering(
    const Qt::partial_ordering *lhs,
    const QPartialOrdering *rhs) {
  return operator!=(*lhs, *rhs);
}




//  QPartialOrdering::~QPartialOrdering()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPartialOrderingD1Ev(QPartialOrdering *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPartialOrdering::QPartialOrdering(const QPartialOrdering &other)
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_ZN16QPartialOrderingC1ERKS_(
    const QPartialOrdering *other) {
  return new QPartialOrdering(*other);
}



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPartialOrdering, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPartialOrdering() {
  return new QMetaType(QMetaType::fromType<QPartialOrdering>());
}

//  Written by hand on 2026-12-08, for the public constants of QPartialOrdering:
//  each ritual gives a copy of one, which Python owns. Qt declares them
//  'static const' and defines them in qcompare.h, so C++ reads them
//  there; the constructor they are made with is Qt's private one.
extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_Less() {
  return new QPartialOrdering(QPartialOrdering::Less);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_Equivalent() {
  return new QPartialOrdering(QPartialOrdering::Equivalent);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_Greater() {
  return new QPartialOrdering(QPartialOrdering::Greater);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_Unordered() {
  return new QPartialOrdering(QPartialOrdering::Unordered);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_less() {
  return new QPartialOrdering(QPartialOrdering::less);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_equivalent() {
  return new QPartialOrdering(QPartialOrdering::equivalent);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_greater() {
  return new QPartialOrdering(QPartialOrdering::greater);
}

extern "C" Q_DECL_EXPORT
QPartialOrdering *ritual_cute_q_partial_ordering_unordered() {
  return new QPartialOrdering(QPartialOrdering::unordered);
}
