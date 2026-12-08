//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qsimplex_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsimplex_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qsimplex_p.h>
#include <QtCore/qset.h>
#include <QtCore/qdebug.h>
#include <stdlib.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/graphicsview/qsimplex_p.cpp, line 621, as _ZN18QSimplexConstraint6invertEv
inline void QSimplexConstraint::invert()
{
    constant = -constant;
    ratio = Ratio(2 - ratio);

    for (auto iter = variables.begin(); iter != variables.end(); ++iter)
        iter.value() = -iter.value();
}
//  -----------------------------------------------------------------------

//  QSimplexConstraint::QSimplexConstraint()
extern "C" Q_DECL_EXPORT
QSimplexConstraint *ritual_ZN18QSimplexConstraintC1Ev() {
  return new QSimplexConstraint();
}

//  void QSimplexConstraint::invert()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSimplexConstraint6invertEv(QSimplexConstraint *self) {
  self->invert();
}

//  bool QSimplexConstraint::isSatisfied()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QSimplexConstraint11isSatisfiedEv(QSimplexConstraint *self) {
  return self->isSatisfied();
}

#if defined(QT_DEBUG)
//  QString QSimplexConstraint::toString()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QSimplexConstraint8toStringEv(QSimplexConstraint *self) {
  return new QString(self->toString());
}
#endif  // defined(QT_DEBUG)

//  QList<QSimplexConstraint *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSimplexConstraint *> *ritual_list_make_QSimplexConstraint_ptr() {
  return new QList<QSimplexConstraint *>();
}

//  void QList<QSimplexConstraint *>::append(const QSimplexConstraint *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSimplexConstraint_ptr(
    QList<QSimplexConstraint *> *self,
    QSimplexConstraint *element) {
  self->append(element);
}

//  qsizetype QList<QSimplexConstraint *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSimplexConstraint_ptr(
    const QList<QSimplexConstraint *> *self) {
  return self->size();
}

//  const QSimplexConstraint * &QList<QSimplexConstraint *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSimplexConstraint *ritual_list_at_QSimplexConstraint_ptr(
    const QList<QSimplexConstraint *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSimplexConstraint *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSimplexConstraint_ptr(
    QList<QSimplexConstraint *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member qreal QSimplexConstraint::constant
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QSimplexConstraint8constant(QSimplexConstraint *self) {
  return self->constant;
}

//  writes the data member qreal QSimplexConstraint::constant
extern "C" Q_DECL_EXPORT
void ritual_set_18QSimplexConstraint8constant(
    QSimplexConstraint *self,
    qreal value) {
  self->constant = value;
}

//  reads the data member Ratio QSimplexConstraint::ratio
extern "C" Q_DECL_EXPORT
QSimplexConstraint::Ratio ritual_get_18QSimplexConstraint5ratio(
    QSimplexConstraint *self) {
  return self->ratio;
}

//  writes the data member Ratio QSimplexConstraint::ratio
extern "C" Q_DECL_EXPORT
void ritual_set_18QSimplexConstraint5ratio(
    QSimplexConstraint *self,
    QSimplexConstraint::Ratio value) {
  self->ratio = value;
}

//  reads the data member QConcreteSimplexVariable *
//      QSimplexConstraint::artificial
extern "C" Q_DECL_EXPORT
QConcreteSimplexVariable *ritual_get_18QSimplexConstraint10artificial(
    QSimplexConstraint *self) {
  return self->artificial;
}

//  writes the data member QConcreteSimplexVariable *
//      QSimplexConstraint::artificial
extern "C" Q_DECL_EXPORT
void ritual_set_18QSimplexConstraint10artificial(
    QSimplexConstraint *self,
    QConcreteSimplexVariable *value) {
  self->artificial = value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  reads the data member QHash<QSimplexVariable *, qreal>
//      QSimplexConstraint::variables
extern "C" Q_DECL_EXPORT
QHash<QSimplexVariable *, double> *ritual_get_18QSimplexConstraint9variables(
    QSimplexConstraint *self) {
  return &self->variables;
}

//  writes the data member QHash<QSimplexVariable *, qreal>
//      QSimplexConstraint::variables
extern "C" Q_DECL_EXPORT
void ritual_set_18QSimplexConstraint9variables(
    QSimplexConstraint *self,
    const QHash<QSimplexVariable *, double> *value) {
  self->variables = *value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QSimplexConstraint, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSimplexConstraint() {
  return new QMetaType(QMetaType::fromType<QSimplexConstraint>());
}

//  the QMetaType of QList<QSimplexConstraint *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSimplexConstraint_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSimplexConstraint *>>());
}

//  the QMetaSequence of QList<QSimplexConstraint *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSimplexConstraint_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSimplexConstraint *>>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
