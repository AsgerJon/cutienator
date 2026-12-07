//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlibrary_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(library)
#if QT_CONFIG(library)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlibrary_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLibraryPrivate::Deleter::~Deleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QLibraryPrivate7DeleterD1Ev(QLibraryPrivate::Deleter *self) {
  delete self;
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(library)
#if QT_CONFIG(library)

//  QLibraryPrivate::Deleter::Deleter()
extern "C" Q_DECL_EXPORT
QLibraryPrivate::Deleter *ritual_ZN15QLibraryPrivate7DeleterC1Ev() {
  return new QLibraryPrivate::Deleter();
}

//  QLibraryPrivate::Deleter::Deleter(const QLibraryPrivate::Deleter &other)
extern "C" Q_DECL_EXPORT
QLibraryPrivate::Deleter *ritual_ZN15QLibraryPrivate7DeleterC1ERKS0_(
    const QLibraryPrivate::Deleter *other) {
  return new QLibraryPrivate::Deleter(*other);
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(library)
#if QT_CONFIG(library)

//  the QMetaType of QLibraryPrivate::Deleter, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLibraryPrivate_Deleter() {
  return new QMetaType(QMetaType::fromType<QLibraryPrivate::Deleter>());
}

#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library)
