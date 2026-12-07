//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtTaskTree/QtTaskTree>

//  QtTaskTree::Forever::Forever(const GroupItems &children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Forever *ritual_ZN10QtTaskTree7ForeverC1ERK5QListINS_9GroupItemEE(
    const QtTaskTree::GroupItems *children) {
  return new QtTaskTree::Forever(*children);
}

//  QtTaskTree::Forever::Forever(std::initializer_list<GroupItem> children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Forever *ritual_ZN10QtTaskTree7ForeverC1ESt16initializer_listINS_9GroupItemEE(
    const std::initializer_list<QtTaskTree::GroupItem> *children) {
  return new QtTaskTree::Forever(*children);
}

//  Group QtTaskTree::Forever::operator Group() const
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZNK10QtTaskTree7ForevercvNS_5GroupEEv(
    const QtTaskTree::Forever *self) {
  return new QtTaskTree::Group(self->operator QtTaskTree::Group());
}

//  QtTaskTree::Forever::~Forever()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree7ForeverD1Ev(QtTaskTree::Forever *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::Forever::Forever(const QtTaskTree::Forever &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Forever *ritual_ZN10QtTaskTree7ForeverC1ERKS0_(
    const QtTaskTree::Forever *other) {
  return new QtTaskTree::Forever(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::Forever, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_Forever() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::Forever>());
}
