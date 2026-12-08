//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrenderer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QSGNodeDumper::dump(QSGNode *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGNodeDumper4dumpEP7QSGNode(QSGNode *n) {
  QSGNodeDumper::dump(n);
}

//  QSGNodeDumper::QSGNodeDumper()
extern "C" Q_DECL_EXPORT
QSGNodeDumper *ritual_ZN13QSGNodeDumperC1Ev() {
  return new QSGNodeDumper();
}

//  void QSGNodeDumper::visitNode(QSGNode *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGNodeDumper9visitNodeEP7QSGNode(
    QSGNodeDumper *self,
    QSGNode *n) {
  self->visitNode(n);
}

//  void QSGNodeDumper::visitChildren(QSGNode *n)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGNodeDumper13visitChildrenEP7QSGNode(
    QSGNodeDumper *self,
    QSGNode *n) {
  self->visitChildren(n);
}

//  QSGNodeDumper::~QSGNodeDumper()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSGNodeDumperD1Ev(QSGNodeDumper *self) {
  delete self;
}

//  void QSGNodeDumper::visitNode(QSGNode *n)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSGNodeDumper9visitNodeEP7QSGNode(
    QSGNodeDumper *self,
    QSGNode *n) {
  self->QSGNodeDumper::visitNode(n);
}

//  void QSGNodeDumper::visitChildren(QSGNode *n)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QSGNodeDumper13visitChildrenEP7QSGNode(
    QSGNodeDumper *self,
    QSGNode *n) {
  self->QSGNodeDumper::visitChildren(n);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGNodeDumper::QSGNodeDumper(const QSGNodeDumper &other)
extern "C" Q_DECL_EXPORT
QSGNodeDumper *ritual_ZN13QSGNodeDumperC1ERKS_(const QSGNodeDumper *other) {
  return new QSGNodeDumper(*other);
}

//  reads the data member int QSGNodeDumper::m_indent
extern "C" Q_DECL_EXPORT
int ritual_get_13QSGNodeDumper8m_indent(QSGNodeDumper *self) {
  return self->m_indent;
}

//  writes the data member int QSGNodeDumper::m_indent
extern "C" Q_DECL_EXPORT
void ritual_set_13QSGNodeDumper8m_indent(QSGNodeDumper *self, int value) {
  self->m_indent = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGNodeDumper, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGNodeDumper() {
  return new QMetaType(QMetaType::fromType<QSGNodeDumper>());
}
