//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcompare.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_partial_ordering_less,
//  ritual_cute_partial_ordering_equivalent,
//  ritual_cute_partial_ordering_greater,
//  ritual_cute_partial_ordering_unordered, written by hand on 2026-12-08 and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qcompare.h>
#include <QtCore/qflags.h>













//  bool operator==(partial_ordering lhs, partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QteqENS_16partial_orderingES0_(
    const Qt::partial_ordering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(partial_ordering lhs, partial_ordering rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN2QtneENS_16partial_orderingES0_(
    const Qt::partial_ordering *lhs,
    const Qt::partial_ordering *rhs) {
  return operator!=(*lhs, *rhs);
}




//  Qt::partial_ordering::~partial_ordering()
extern "C" Q_DECL_EXPORT
void ritual_ZN2Qt16partial_orderingD1Ev(Qt::partial_ordering *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt::partial_ordering::partial_ordering(const Qt::partial_ordering &other)
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_ZN2Qt16partial_orderingC1ERKS0_(
    const Qt::partial_ordering *other) {
  return new Qt::partial_ordering(*other);
}



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt::partial_ordering, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt_partial_ordering() {
  return new QMetaType(QMetaType::fromType<Qt::partial_ordering>());
}

//  Written by hand on 2026-12-08, for the public constants of Qt::partial_ordering:
//  each ritual gives a copy of one, which Python owns. Qt declares them
//  'static const' and defines them in qcompare.h, so C++ reads them
//  there; the constructor they are made with is Qt's private one.
extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_cute_partial_ordering_less() {
  return new Qt::partial_ordering(Qt::partial_ordering::less);
}

extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_cute_partial_ordering_equivalent() {
  return new Qt::partial_ordering(Qt::partial_ordering::equivalent);
}

extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_cute_partial_ordering_greater() {
  return new Qt::partial_ordering(Qt::partial_ordering::greater);
}

extern "C" Q_DECL_EXPORT
Qt::partial_ordering *ritual_cute_partial_ordering_unordered() {
  return new Qt::partial_ordering(Qt::partial_ordering::unordered);
}
