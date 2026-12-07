//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCss::StyleSelector::NodePtr::~NodePtr()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss13StyleSelector7NodePtrD1Ev(
    QCss::StyleSelector::NodePtr *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::StyleSelector::NodePtr::NodePtr()
extern "C" Q_DECL_EXPORT
QCss::StyleSelector::NodePtr *ritual_ZN4QCss13StyleSelector7NodePtrC1Ev() {
  return new QCss::StyleSelector::NodePtr();
}

//  QCss::StyleSelector::NodePtr::NodePtr(const QCss::StyleSelector::NodePtr
//      &other)
extern "C" Q_DECL_EXPORT
QCss::StyleSelector::NodePtr *ritual_ZN4QCss13StyleSelector7NodePtrC1ERKS1_(
    const QCss::StyleSelector::NodePtr *other) {
  return new QCss::StyleSelector::NodePtr(*other);
}

//  reads the data member void * QCss::StyleSelector::NodePtr::ptr
extern "C" Q_DECL_EXPORT
void *ritual_get_4QCss13StyleSelector7NodePtr3ptr(
    QCss::StyleSelector::NodePtr *self) {
  return self->ptr;
}

//  writes the data member void * QCss::StyleSelector::NodePtr::ptr
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13StyleSelector7NodePtr3ptr(
    QCss::StyleSelector::NodePtr *self,
    void *value) {
  self->ptr = value;
}

//  reads the data member int QCss::StyleSelector::NodePtr::id
extern "C" Q_DECL_EXPORT
int ritual_get_4QCss13StyleSelector7NodePtr2id(
    QCss::StyleSelector::NodePtr *self) {
  return self->id;
}

//  writes the data member int QCss::StyleSelector::NodePtr::id
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss13StyleSelector7NodePtr2id(
    QCss::StyleSelector::NodePtr *self,
    int value) {
  self->id = value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::StyleSelector::NodePtr, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_StyleSelector_NodePtr() {
  return new QMetaType(QMetaType::fromType<QCss::StyleSelector::NodePtr>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
