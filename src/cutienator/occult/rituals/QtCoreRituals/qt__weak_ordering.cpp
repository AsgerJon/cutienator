//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_weak_ordering_less, ritual_cute_weak_ordering_equivalent,
//  ritual_cute_weak_ordering_greater, written by hand on 2026-12-08 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qcompare.h>
#include <QtCore/qflags.h>

//  partial_ordering Qt::weak_ordering::operator partial_ordering() const
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_ZNK2Qt13weak_orderingcvNS_16partial_orderingEEv(
    const Qt::weak_ordering *self) {
  return new Qt::partial_ordering(self->operator Qt::partial_ordering());
}













//  bool operator==(weak_ordering lhs, weak_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqENS_13weak_orderingES0_(
    const Qt::weak_ordering *lhs,
    const Qt::weak_ordering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(weak_ordering lhs, weak_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneENS_13weak_orderingES0_(
    const Qt::weak_ordering *lhs,
    const Qt::weak_ordering *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(weak_ordering lhs, partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqENS_13weak_orderingENS_16partial_orderingE(
    const Qt::weak_ordering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(weak_ordering lhs, partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneENS_13weak_orderingENS_16partial_orderingE(
    const Qt::weak_ordering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator==(partial_ordering lhs, weak_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqENS_16partial_orderingENS_13weak_orderingE(
    const Qt::partial_ordering *lhs,
    const Qt::weak_ordering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(partial_ordering lhs, weak_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneENS_16partial_orderingENS_13weak_orderingE(
    const Qt::partial_ordering *lhs,
    const Qt::weak_ordering *rhs) {
  return operator!=(*lhs, *rhs);
}


//  Qt::weak_ordering::~weak_ordering()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt13weak_orderingD1Ev(Qt::weak_ordering *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt::weak_ordering::weak_ordering(const Qt::weak_ordering &other)
extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_ZN2Qt13weak_orderingC1ERKS0_(
    const Qt::weak_ordering *other) {
  return new Qt::weak_ordering(*other);
}



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt::weak_ordering, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt_weak_ordering() {
  return new QMetaType(QMetaType::fromType<Qt::weak_ordering>());
}

//  Written by hand on 2026-12-08, for the public constants of Qt::weak_ordering:
//  each ritual gives a copy of one, which Python owns. Qt declares them
//  'static const' and defines them in qcompare.h, so C++ reads them
//  there; the constructor they are made with is Qt's private one.
extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_cute_weak_ordering_less() {
  return new Qt::weak_ordering(Qt::weak_ordering::less);
}

extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_cute_weak_ordering_equivalent() {
  return new Qt::weak_ordering(Qt::weak_ordering::equivalent);
}

extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_cute_weak_ordering_greater() {
  return new Qt::weak_ordering(Qt::weak_ordering::greater);
}
