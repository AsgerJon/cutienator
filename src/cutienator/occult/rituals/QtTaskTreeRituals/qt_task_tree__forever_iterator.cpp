//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qmetatype.h>

//  QtTaskTree::ForeverIterator::ForeverIterator()
extern "C" Q_DECL_EXPORT
QtTaskTree::ForeverIterator *ritual_ZN10QtTaskTree15ForeverIteratorC1Ev() {
  return new QtTaskTree::ForeverIterator();
}

//  QtTaskTree::ForeverIterator::ForeverIterator(const
//      QtTaskTree::ForeverIterator &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ForeverIterator *ritual_ZN10QtTaskTree15ForeverIteratorC1ERKS0_(
    const QtTaskTree::ForeverIterator *other) {
  return new QtTaskTree::ForeverIterator(*other);
}

//  QtTaskTree::ForeverIterator::~ForeverIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree15ForeverIteratorD1Ev(
    QtTaskTree::ForeverIterator *self) {
  delete self;
}

//  the QMetaType of QtTaskTree::ForeverIterator, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_ForeverIterator() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::ForeverIterator>());
}
