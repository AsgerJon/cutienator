//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmdiarea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  void QMdi::SimpleCascader::rearrange(QList<QWidget *> &widgets, const
//      QRect &domain) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QMdi14SimpleCascader9rearrangeER5QListIP7QWidgetERK5QRect(
    const QMdi::SimpleCascader *self,
    QList<QWidget *> *widgets,
    const QRect *domain) {
  self->rearrange(*widgets, *domain);
}

//  Type QMdi::SimpleCascader::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_ZNK4QMdi14SimpleCascader4typeEv(
    const QMdi::SimpleCascader *self) {
  return self->type();
}

//  QMdi::SimpleCascader::~SimpleCascader()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QMdi14SimpleCascaderD1Ev(QMdi::SimpleCascader *self) {
  delete self;
}

//  Type QMdi::SimpleCascader::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_own_ZNK4QMdi14SimpleCascader4typeEv(
    const QMdi::SimpleCascader *self) {
  return self->QMdi::SimpleCascader::type();
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmdiarea_p.h>
#include <QtWidgets/QApplication>
#include <QtWidgets/QStyle>
#include <QtCore/QChildEvent>
#include <QtGui/QResizeEvent>
#include <QtWidgets/QScrollBar>
#include <QtCore/QtAlgorithms>
#include <QtGui/QPainter>
#include <QtGui/QFontMetrics>
#include <QtWidgets/QStyleOption>
#include <QtCore/QDebug>
#include <QtCore/qmath.h>
#if QT_CONFIG(menu)
#include <QtWidgets/qmenu.h>
#endif
#include <QtWidgets/private/qlayoutengine_p.h>
#include <algorithm>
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

//  from src/widgets/widgets/qmdiarea.cpp, line 147, as local:qmdiarea.cpp:sanityCheck
static bool sanityCheck(const QMdiSubWindow * const child, const char *where)
{
    if (Q_UNLIKELY(!child)) {
        const char error[] = "null pointer";
        Q_ASSERT_X(false, where, error);
        qWarning("%s:%s", where, error);
        return false;
    }
    return true;
}

//  from src/widgets/widgets/qmdiarea.cpp, line 158, as local:qmdiarea.cpp:sanityCheck@158
static bool sanityCheck(const QList<QWidget *> &widgets, const int index, const char *where)
{
    if (Q_UNLIKELY(index < 0 || index >= widgets.size())) {
        const char error[] = "index out of range";
        Q_ASSERT_X(false, where, error);
        qWarning("%s:%s", where, error);
        return false;
    }
    if (Q_UNLIKELY(!widgets.at(index))) {
        const char error[] = "null pointer";
        Q_ASSERT_X(false, where, error);
        qWarning("%s:%s", where, error);
        return false;
    }
    return true;
}

//  from src/widgets/widgets/qmdiarea.cpp, line 289, as _ZNK4QMdi14SimpleCascader9rearrangeER5QListIP7QWidgetERK5QRect
namespace QMdi {
using namespace Qt::StringLiterals;
inline void SimpleCascader::rearrange(QList<QWidget *> &widgets, const QRect &domain) const
{
    if (widgets.isEmpty())
        return;

    // Tunables:
    const int topOffset = 0;
    const int bottomOffset = 50;
    const int leftOffset = 0;
    const int rightOffset = 100;
    const int dx = 10;

    QStyleOptionTitleBar options;
    options.initFrom(widgets.at(0));
    int titleBarHeight = widgets.at(0)->style()->pixelMetric(QStyle::PM_TitleBarHeight, &options, widgets.at(0));
    const QFontMetrics fontMetrics = QFontMetrics(QApplication::font("QMdiSubWindowTitleBar"));
    const int dy = qMax(titleBarHeight - (titleBarHeight - fontMetrics.height()) / 2, 1)
        + widgets.at(0)->style()->pixelMetric(QStyle::PM_FocusFrameVMargin, nullptr, widgets.at(0));

    const int n = widgets.size();
    const int nrows = qMax((domain.height() - (topOffset + bottomOffset)) / dy, 1);
    const int ncols = qMax(n / nrows + ((n % nrows) ? 1 : 0), 1);
    const int dcol = (domain.width() - (leftOffset + rightOffset)) / ncols;

    int i = 0;
    for (int row = 0; row < nrows; ++row) {
        for (int col = 0; col < ncols; ++col) {
            const int x = leftOffset + row * dx + col * dcol;
            const int y = topOffset + row * dy;
            if (!sanityCheck(widgets, i, "SimpleCascader"))
                continue;
            QWidget *widget = widgets.at(i++);
            QRect newGeometry = QRect(QPoint(x, y), widget->sizeHint());
            widget->setGeometry(QStyle::visualRect(widget->layoutDirection(), domain, newGeometry));
            if (i == n)
                return;
        }
    }
}
}  // namespace QMdi

//  -----------------------------------------------------------------------

//  QMdi::SimpleCascader::SimpleCascader()
extern "C" Q_DECL_EXPORT
QMdi::SimpleCascader *ritual_ZN4QMdi14SimpleCascaderC1Ev() {
  return new QMdi::SimpleCascader();
}

//  QMdi::SimpleCascader::SimpleCascader(const QMdi::SimpleCascader &other)
extern "C" Q_DECL_EXPORT
QMdi::SimpleCascader *ritual_ZN4QMdi14SimpleCascaderC1ERKS0_(
    const QMdi::SimpleCascader *other) {
  return new QMdi::SimpleCascader(*other);
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  the QMetaType of QMdi::SimpleCascader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMdi_SimpleCascader() {
  return new QMetaType(QMetaType::fromType<QMdi::SimpleCascader>());
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
