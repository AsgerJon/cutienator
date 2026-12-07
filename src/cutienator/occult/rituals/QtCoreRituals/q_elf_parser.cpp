//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qelfparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(library) && defined(Q_OS_UNIX) && !defined(Q_OS_DARWIN)
#if QT_CONFIG(library)
#if defined(Q_OF_ELF)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qelfparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QElfParser::~QElfParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QElfParserD1Ev(QElfParser *self) {
  delete self;
}

#endif  // defined(Q_OF_ELF)
#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library) && defined(Q_OS_UNIX) && !defined(Q_OS_DARWIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(library) && defined(Q_OS_UNIX) && !defined(Q_OS_DARWIN)
#if QT_CONFIG(library)
#if defined(Q_OF_ELF)

//  QElfParser::QElfParser()
extern "C" Q_DECL_EXPORT
QElfParser *ritual_ZN10QElfParserC1Ev() {
  return new QElfParser();
}

//  QElfParser::QElfParser(const QElfParser &other)
extern "C" Q_DECL_EXPORT
QElfParser *ritual_ZN10QElfParserC1ERKS_(const QElfParser *other) {
  return new QElfParser(*other);
}

#endif  // defined(Q_OF_ELF)
#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library) && defined(Q_OS_UNIX) && !defined(Q_OS_DARWIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(library) && defined(Q_OS_UNIX) && !defined(Q_OS_DARWIN)
#if QT_CONFIG(library)
#if defined(Q_OF_ELF)

//  the QMetaType of QElfParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QElfParser() {
  return new QMetaType(QMetaType::fromType<QElfParser>());
}

#endif  // defined(Q_OF_ELF)
#endif  // QT_CONFIG(library)
#endif  // QT_CONFIG(library) && defined(Q_OS_UNIX) && !defined(Q_OS_DARWIN)
