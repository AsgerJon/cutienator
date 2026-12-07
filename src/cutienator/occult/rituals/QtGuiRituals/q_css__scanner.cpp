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
#include <QtCore/qstring.h>

//  QString QCss::Scanner::preprocess(const QString &input, bool
//      *hasEscapeSequences)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN4QCss7Scanner10preprocessERK7QStringPb(
    const QString *input,
    bool *hasEscapeSequences) {
  return new QString(QCss::Scanner::preprocess(*input, hasEscapeSequences));
}

//  void QCss::Scanner::scan(const QString &preprocessedInput, QList<Symbol>
//      *symbols)
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss7Scanner4scanERK7QStringP5QListINS_6SymbolEE(
    const QString *preprocessedInput,
    QList<QCss::Symbol> *symbols) {
  QCss::Scanner::scan(*preprocessedInput, symbols);
}

//  QCss::Scanner::~Scanner()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss7ScannerD1Ev(QCss::Scanner *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::Scanner::Scanner()
extern "C" Q_DECL_EXPORT
QCss::Scanner *ritual_ZN4QCss7ScannerC1Ev() {
  return new QCss::Scanner();
}

//  QCss::Scanner::Scanner(const QCss::Scanner &other)
extern "C" Q_DECL_EXPORT
QCss::Scanner *ritual_ZN4QCss7ScannerC1ERKS0_(const QCss::Scanner *other) {
  return new QCss::Scanner(*other);
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  the QMetaType of QCss::Scanner, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCss_Scanner() {
  return new QMetaType(QMetaType::fromType<QCss::Scanner>());
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
