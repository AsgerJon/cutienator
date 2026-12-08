//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qmetatype.h>

//  QtTaskTree::GroupItem::GroupHandler::GroupHandler()
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupHandler *ritual_ZN10QtTaskTree9GroupItem12GroupHandlerC1Ev() {
  return new QtTaskTree::GroupItem::GroupHandler();
}

//  QtTaskTree::GroupItem::GroupHandler::GroupHandler(const
//      QtTaskTree::GroupItem::GroupHandler &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::GroupHandler *ritual_ZN10QtTaskTree9GroupItem12GroupHandlerC1ERKS1_(
    const QtTaskTree::GroupItem::GroupHandler *other) {
  return new QtTaskTree::GroupItem::GroupHandler(*other);
}

//  QtTaskTree::GroupItem::GroupHandler::~GroupHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9GroupItem12GroupHandlerD1Ev(
    QtTaskTree::GroupItem::GroupHandler *self) {
  delete self;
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

//  the QMetaType of QtTaskTree::GroupItem::GroupHandler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_GroupItem_GroupHandler() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::GroupItem::GroupHandler>());
}
