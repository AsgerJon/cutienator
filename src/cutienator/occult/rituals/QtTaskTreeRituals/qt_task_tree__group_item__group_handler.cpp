//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  QtTaskTree::GroupItem::GroupHandler::GroupHandler()
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupHandler *ritual_ZN10QtTaskTree9GroupItem12GroupHandlerC1Ev() {
  return new QtTaskTree::GroupItem::GroupHandler();
}

//  reads the data member CallDone
//      QtTaskTree::GroupItem::GroupHandler::m_callDoneFlags
extern "C" Q_DECL_EXPORT
int ritual_get_10QtTaskTree9GroupItem12GroupHandler15m_callDoneFlags(
    QtTaskTree::GroupItem::GroupHandler *self) {
  return static_cast<int>(self->m_callDoneFlags.toInt());
}

//  writes the data member CallDone
//      QtTaskTree::GroupItem::GroupHandler::m_callDoneFlags
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree9GroupItem12GroupHandler15m_callDoneFlags(
    QtTaskTree::GroupItem::GroupHandler *self,
    int value) {
  self->m_callDoneFlags = QFlags<QtTaskTree::CallDoneFlag>::fromInt(value);
}
