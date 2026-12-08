//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qbsptree_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qbsptree_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBspTree::Data::Data(void *p)
extern "C" Q_DECL_EXPORT
QBspTree::Data *ritual_ZN8QBspTree4DataC1EPv(void *p) {
  return new QBspTree::Data(p);
}

//  QBspTree::Data::Data(int n)
extern "C" Q_DECL_EXPORT
QBspTree::Data *ritual_ZN8QBspTree4DataC1Ei(int n) {
  return new QBspTree::Data(n);
}

//  QBspTree::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QBspTree4DataD1Ev(QBspTree::Data *self) {
  delete self;
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)

//  QBspTree::Data::Data(const QBspTree::Data &other)
extern "C" Q_DECL_EXPORT
QBspTree::Data *ritual_ZN8QBspTree4DataC1ERKS0_(
    const QBspTree::Data *other) {
  return new QBspTree::Data(*other);
}

#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)

//  the QMetaType of QBspTree::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBspTree_Data() {
  return new QMetaType(QMetaType::fromType<QBspTree::Data>());
}

#endif  // QT_CONFIG(itemviews)
