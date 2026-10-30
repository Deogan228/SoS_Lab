package com.ems.report;

import com.ems.dao.SessionDao;
import io.jmix.reports.runner.ReportRunner;
import io.jmix.reports.yarg.reporting.ReportOutputDocument;
import org.springframework.stereotype.Service;

import java.util.Optional;
import java.util.UUID;

/** Запуск отчёта модулем JMIX Reports. */
@Service
public class SessionReportService {

    private final SessionDao sessionDao;
    private final ReportRunner reportRunner;

    public SessionReportService(SessionDao sessionDao, ReportRunner reportRunner) {
        this.sessionDao = sessionDao;
        this.reportRunner = reportRunner;
    }

    /** Отчёт по сеансу в формате DOCX; пусто, если сеанса нет. */
    public Optional<ReportOutputDocument> sessionReport(UUID sessionId) {
        return sessionDao.findById(sessionId)
                .map(session -> reportRunner.byReportCode(SessionReport.CODE)
                        .addParam(SessionReport.PARAM, session)
                        .run());
    }
}
