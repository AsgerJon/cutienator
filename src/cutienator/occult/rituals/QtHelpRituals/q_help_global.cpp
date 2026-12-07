//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/qhelp_global.h, Qt 6.12.0. Changes made here are lost.
#include <QtHelp/qhelp_global.h>
#include <QtCore/qstring.h>

//  QString QHelpGlobal::uniquifyConnectionName(const QString &name, void
//      *pointer)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QHelpGlobal22uniquifyConnectionNameERK7QStringPv(
    const QString *name,
    void *pointer) {
  return new QString(QHelpGlobal::uniquifyConnectionName(*name, pointer));
}

//  QString QHelpGlobal::documentTitle(const QString &content)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QHelpGlobal13documentTitleERK7QString(
    const QString *content) {
  return new QString(QHelpGlobal::documentTitle(*content));
}

//  QHelpGlobal::~QHelpGlobal()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QHelpGlobalD1Ev(QHelpGlobal *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QHelpGlobal::QHelpGlobal()
extern "C" Q_DECL_EXPORT
QHelpGlobal *ritual_ZN11QHelpGlobalC1Ev() {
  return new QHelpGlobal();
}

//  QHelpGlobal::QHelpGlobal(const QHelpGlobal &other)
extern "C" Q_DECL_EXPORT
QHelpGlobal *ritual_ZN11QHelpGlobalC1ERKS_(const QHelpGlobal *other) {
  return new QHelpGlobal(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpGlobal, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpGlobal() {
  return new QMetaType(QMetaType::fromType<QHelpGlobal>());
}
