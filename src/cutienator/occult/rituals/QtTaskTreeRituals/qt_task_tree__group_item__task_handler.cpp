//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qmetatype.h>

//  QtTaskTree::GroupItem::TaskHandler::TaskHandler()
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::TaskHandler *ritual_ZN10QtTaskTree9GroupItem11TaskHandlerC1Ev() {
  return new QtTaskTree::GroupItem::TaskHandler();
}

//  QtTaskTree::GroupItem::TaskHandler::TaskHandler(const
//      QtTaskTree::GroupItem::TaskHandler &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem::TaskHandler *ritual_ZN10QtTaskTree9GroupItem11TaskHandlerC1ERKS1_(
    const QtTaskTree::GroupItem::TaskHandler *other) {
  return new QtTaskTree::GroupItem::TaskHandler(*other);
}

//  QtTaskTree::GroupItem::TaskHandler::~TaskHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree9GroupItem11TaskHandlerD1Ev(
    QtTaskTree::GroupItem::TaskHandler *self) {
  delete self;
}

//  reads the data member CallDone
//      QtTaskTree::GroupItem::TaskHandler::m_callDoneFlags
extern "C" Q_DECL_EXPORT
int ritual_get_10QtTaskTree9GroupItem11TaskHandler15m_callDoneFlags(
    QtTaskTree::GroupItem::TaskHandler *self) {
  return static_cast<int>(self->m_callDoneFlags.toInt());
}

//  writes the data member CallDone
//      QtTaskTree::GroupItem::TaskHandler::m_callDoneFlags
extern "C" Q_DECL_EXPORT
void ritual_set_10QtTaskTree9GroupItem11TaskHandler15m_callDoneFlags(
    QtTaskTree::GroupItem::TaskHandler *self,
    int value) {
  self->m_callDoneFlags = QFlags<QtTaskTree::CallDoneFlag>::fromInt(value);
}

//  the QMetaType of QtTaskTree::GroupItem::TaskHandler, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_GroupItem_TaskHandler() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::GroupItem::TaskHandler>());
}
