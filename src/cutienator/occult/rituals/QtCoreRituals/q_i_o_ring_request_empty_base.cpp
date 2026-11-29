//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qioring_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qioring_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QIORingRequestEmptyBase::~QIORingRequestEmptyBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QIORingRequestEmptyBaseD1Ev(QIORingRequestEmptyBase *self) {
  delete self;
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))

//  QIORingRequestEmptyBase::QIORingRequestEmptyBase()
extern "C" Q_DECL_EXPORT
QIORingRequestEmptyBase *ritual_ZN23QIORingRequestEmptyBaseC1Ev() {
  return new QIORingRequestEmptyBase();
}

//  QIORingRequestEmptyBase::QIORingRequestEmptyBase(const
//      QIORingRequestEmptyBase &other)
extern "C" Q_DECL_EXPORT
QIORingRequestEmptyBase *ritual_ZN23QIORingRequestEmptyBaseC1ERKS_(
    const QIORingRequestEmptyBase *other) {
  return new QIORingRequestEmptyBase(*other);
}

#endif  // (QT_CONFIG(liburing)) || (QT_CONFIG(windows_ioring))
