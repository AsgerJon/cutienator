//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtTaskTree/QtTaskTree>

//  QtTaskTree::Group::Group(const GroupItems &children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTree5GroupC1ERK5QListINS_9GroupItemEE(
    const QtTaskTree::GroupItems *children) {
  return new QtTaskTree::Group(*children);
}

//  QtTaskTree::Group::Group(std::initializer_list<GroupItem> children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTree5GroupC1ESt16initializer_listINS_9GroupItemEE(
    const std::initializer_list<QtTaskTree::GroupItem> *children) {
  return new QtTaskTree::Group(*children);
}

//  QtTaskTree::Group::~Group()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree5GroupD1Ev(QtTaskTree::Group *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::Group::Group(const QtTaskTree::Group &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTree5GroupC1ERKS0_(
    const QtTaskTree::Group *other) {
  return new QtTaskTree::Group(*other);
}
